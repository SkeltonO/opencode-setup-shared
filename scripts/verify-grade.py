#!/usr/bin/env python3
"""Check that Lightroom develop settings match the reference JPEG exports.

Every exported JPEG keeps the develop settings it was rendered with in its XMP
packet. This compares those key by key with what the catalog holds for the same
file stem, so "the look matches" is checked per photo instead of assumed.

  verify-grade.py --refs "/Volumes/MAG UNO/FRONTLINE UK"
  verify-grade.py --refs <dir> --catalog "<path>.lrcat" --check-crop

Exit: 0 all good, 1 mismatches, 2 could not run.
Crop is ignored by default because several exports carry a crop the RAWs do not.
"""

import argparse
import re
import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

JPEG_EXTS = {".jpg", ".jpeg"}
RAW_EXTS = {".arw", ".dng", ".nef", ".cr2", ".cr3", ".raf", ".orf", ".rw2", ".tif", ".tiff"}

# Non-visual metadata a JPEG carries; not part of the look.
SKIP = {
    "PresetType", "Cluster", "UUID", "SupportsAmount2", "SupportsAmount",
    "SupportsColor", "SupportsMonochrome", "SupportsHighDynamicRange",
    "SupportsNormalDynamicRange", "SupportsSceneReferred", "SupportsOutputReferred",
    "RequiresRGBTables", "CameraModelRestriction", "Copyright", "ContactInfo",
    "HasSettings", "HasCrop", "AlreadyApplied", "RawFileName", "Version",
    "CameraProfileDigest", "GrainSeed", "LensProfileIsEmbedded",
}
SKIP_PREFIX = ("Crop", "Mask", "AIMask", "Paint", "Retouch")
# Lightroom omits values that equal its own defaults; these are the non-zero ones
# a reference export writes out but the catalog leaves out.
DEFAULTS = {
    "ConvertToGrayscale": "false",
    "WhiteBalance": "As Shot",
    "ToneCurveName2012": "Linear",
    "ColorNoiseReductionDetail": "50",
    "ColorNoiseReductionSmoothness": "50",
    "ParametricShadowSplit": "25",
    "ParametricMidtoneSplit": "50",
    "ParametricHighlightSplit": "75",
    "LookName": "None",
    "LookAmount": "1",
}


def norm(v):
    s = str(v).strip()
    return s[1:-1] if s.startswith('"') and s.endswith('"') else s


def as_nums(v):
    if isinstance(v, list):
        return [float(x) for x in v]
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", norm(v))]


def same(want, got):
    is_list = isinstance(want, list) or isinstance(got, list)
    if is_list:
        try:
            a, b = as_nums(want), as_nums(got)
        except ValueError:
            return norm(want) == norm(got)
        return len(a) == len(b) and all(abs(x - y) <= 0.011 for x, y in zip(a, b))
    try:
        return abs(float(norm(want)) - float(norm(got))) <= 0.011
    except ValueError:
        return norm(want).lower() == norm(got).lower()


def is_default(v):
    return norm(v).lower() in ("", "0", "false", "as shot", "linear", "none")


def parse_xmp(data):
    """crs: attributes plus the ToneCurve sequences, flattened to numbers."""
    out = {}
    look = re.search(rb"<crs:Look>(.*?)</crs:Look>", data, re.S)
    if look:
        block = look.group(1)
        name = re.search(rb'crs:Name="([^"]*)"', block)
        amount = re.search(rb'crs:Amount="([^"]*)"', block)
        if name:
            out["LookName"] = name.group(1).decode("utf-8", "replace")
        if amount:
            out["LookAmount"] = amount.group(1).decode()
        # The look carries its own parameter set; comparing it as top-level keys lies.
        data = data[:look.start()] + data[look.end():]
    for m in re.finditer(rb'crs:([A-Za-z0-9_]+)="([^"]*)"', data):
        out[m.group(1).decode()] = m.group(2).decode("utf-8", "replace")
    for m in re.finditer(rb"<crs:(ToneCurvePV2012\w*)>(.*?)</crs:\1>", data, re.S):
        items = re.findall(rb"<rdf:li>([^<]*)</rdf:li>", m.group(2))
        if items:
            out[m.group(1).decode()] = [float(x) for li in items
                                        for x in re.findall(rb"-?\d+(?:\.\d+)?", li)]
    return out


def parse_settings(text):
    """Lightroom stores settings as `s = { Key = value, List = { 1, 2 }, ... }`."""
    text = text.strip()
    if text.startswith("s = {"):
        text = text[5:].rstrip()
        if text.endswith("}"):
            text = text[:-1]
    out = {}
    key_re = re.compile(r'([A-Za-z_][\w.]*)\s*=\s*')
    i = 0
    while True:
        m = key_re.search(text, i)
        if not m:
            return out
        name, j = m.group(1), m.end()
        if text.startswith("{", j):
            depth, k = 0, j
            while k < len(text):
                if text[k] == "{":
                    depth += 1
                elif text[k] == "}":
                    depth -= 1
                    if depth == 0:
                        break
                k += 1
            raw = text[j:k + 1]
            if name == "Look":
                nm = re.search(r'Name\s*=\s*"([^"]*)"', raw)
                am = re.search(r"Amount\s*=\s*(-?[\d.]+)", raw)
                if nm:
                    out["LookName"] = nm.group(1)
                if am:
                    out["LookAmount"] = am.group(1)
            else:
                try:
                    out[name] = as_nums(raw)
                except ValueError:
                    out[name] = raw
            i = k + 1
        elif text.startswith('"', j):
            k = text.index('"', j + 1)
            out[name] = text[j + 1:k]
            i = k + 1
        else:
            k = text.find(",", j)
            k = len(text) if k == -1 else k
            out[name] = text[j:k].strip()
            i = k + 1


def find_catalog(explicit):
    if explicit:
        p = Path(explicit).expanduser()
        if not p.is_file():
            sys.exit(f"no catalog at {p}")
        return p
    cands = list(Path.home().glob("Pictures/*/*.lrcat")) + list(Path.home().glob("Pictures/*.lrcat"))
    if not cands:
        sys.exit("no .lrcat under ~/Pictures; pass --catalog")
    return max(cands, key=lambda p: p.stat().st_mtime)


def catalog_settings(catalog):
    """Read settings from a copy so a running Lightroom cannot block or stale it."""
    tmp = Path(tempfile.mkdtemp(prefix="verify-grade-"))
    try:
        copy = tmp / catalog.name
        shutil.copy2(catalog, copy)
        for suffix in ("-wal", "-shm"):
            side = catalog.with_name(catalog.name + suffix)
            if side.exists():
                shutil.copy2(side, copy.with_name(copy.name + suffix))
        db = sqlite3.connect(f"file:{copy}?mode=ro", uri=True)
    except sqlite3.Error as e:
        shutil.rmtree(tmp, ignore_errors=True)
        sys.exit(f"cannot read catalog: {e}")
    try:
        return _settings_rows(db)
    finally:
        db.close()
        shutil.rmtree(tmp, ignore_errors=True)


def _settings_rows(db):
    out = {}
    jpg = {e[1:] for e in JPEG_EXTS}
    for stem, ext, text in db.execute(
            "select f.baseName, f.extension, s.text from AgLibraryFile f "
            "join Adobe_images i on i.rootFile = f.id_local "
            "join Adobe_imageDevelopSettings s on s.id_local = i.developSettingsIDCache"):
        # A card import can hold both the JPEG and the RAW of one frame; the RAW wins.
        if stem not in out or (ext or "").lower() not in jpg:
            out[stem] = text
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--refs", required=True, help="folder of exported reference JPEGs")
    ap.add_argument("--catalog", help=".lrcat file (default: newest under ~/Pictures)")
    ap.add_argument("--check-crop", action="store_true", help="also compare crop keys")
    ap.add_argument("--max-diffs", type=int, default=8, help="diffs printed per photo")
    args = ap.parse_args()

    refs_dir = Path(args.refs).expanduser()
    refs = sorted(p for p in refs_dir.rglob("*") if p.suffix.lower() in JPEG_EXTS)
    if not refs:
        sys.exit(f"no JPEGs in {refs_dir}")

    catalog = find_catalog(args.catalog)
    settings = catalog_settings(catalog)
    print(f"catalog: {catalog}")
    print(f"refs   : {refs_dir} ({len(refs)} jpeg)")

    wrong, missing, key_counts = {}, [], {}
    compared = []
    for ref in refs:
        want = parse_xmp(ref.read_bytes())
        text = settings.get(ref.stem)
        if text is None:
            missing.append(ref.name)
            continue
        got = parse_settings(text)
        diffs, n = [], 0
        for key, expected in sorted(want.items()):
            if key in SKIP or key.startswith(SKIP_PREFIX):
                continue
            if key.startswith("Crop") and not args.check_crop:
                continue
            n += 1
            if key in got:
                if not same(expected, got[key]):
                    diffs.append((key, expected, got[key]))
            elif not is_default(expected) and key not in DEFAULTS:
                diffs.append((key, expected, "(absent)"))
        compared.append(n)
        if diffs:
            wrong[ref.name] = diffs
            for key, _, _ in diffs:
                key_counts[key] = key_counts.get(key, 0) + 1

    print(f"matched: {len(refs) - len(missing)}/{len(refs)}")
    for name in missing:
        print(f"  no catalog photo for {name}")
    print(f"keys   : {min(compared) if compared else 0} per photo (min)")
    print(f"wrong  : {len(wrong)} photo(s)")
    if compared and min(compared) == 0:
        print("error  : no settings were compared; the catalog text did not parse")
        return 2

    for name, diffs in wrong.items():
        print(f"\n{name}")
        for key, expected, got in diffs[:args.max_diffs]:
            print(f"  {key:<28} want {expected!s:<12} got {got}")
        if len(diffs) > args.max_diffs:
            print(f"  ... {len(diffs) - args.max_diffs} more")

    if key_counts:
        print("\nby key:")
        for key, n in sorted(key_counts.items(), key=lambda kv: -kv[1]):
            print(f"  {key:<28} {n} photo(s)")

    return 0 if not wrong and not missing else 1


if __name__ == "__main__":
    sys.exit(main())
