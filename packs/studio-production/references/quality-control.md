# Quality control

Use separate creative, technical, and delivery/operations reviews. Define measurable thresholds in the brief; do not invent universal standards.

For each deliverable track: ID, required spec, test, expected result, actual result, status (PASS/FAIL/NOT TESTED/BLOCKED), reviewer, date, corrective action.

## Severity
- Blocker: corrupted/unopenable output, missing critical content, wrong deliverable, rights/privacy issue, unusable/unsafe interactive build.
- Major: visible/audible defect materially harms work or violates a requirement.
- Minor: localized polish issue.
- Observation: optional subjective improvement.
No blockers in a final master. Major issues require correction or explicit acceptance.

## Photography
Check required coverage/count, focus/motion, exposure/clipping, colour consistency, retouching artifacts, dust/halos/banding, crop, output dimensions/profile/format, metadata/privacy and rights.

## Video / post
Check frame rate, raster, aspect, codec/container, colour tags/levels, audio channels, sync, specified loudness/true peak, captions, titles/spelling/credits, safe areas, offline media, black/frozen frames, flashes, bad transitions and playback. Inspect opening, ending, critical transitions and full runtime for final masters.

## Audio
Check sample rate, bit depth, channel count, clipping, clicks/pops, cut tails, phase/mono where relevant, intelligibility, loudness/true peak if specified, stem alignment, metadata and rights. Listen to the complete output and targeted sections.

## Design / motion / 3D
Check hierarchy, legibility at actual size, contrast, alignment, spacing, spelling, bleed/safe areas, profile, missing fonts/links/textures/plugins, frame rate, timing, flicker, banding, alpha, noise, frame numbering and editable-source dependencies.

## Interactive/live
Test target machine/output chain, performance, latency, sync, startup/shutdown, disconnect/recovery, long-run stability, control mapping, scaling/projection, safe fallback, operator runbook and accessibility.

## Delivery
Compare files to manifest, open/play from destination, check names/versions/specs, include contracted source/project files, dependencies and licenses, exclude temporary/internal/confidential files, record untested checks. Never say a check passed without evidence.
