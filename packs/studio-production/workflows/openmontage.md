# OpenMontage workflow

OpenMontage is an agentic video production system: Python pipelines that research a topic, script it, generate or retrieve footage, narrate, caption and render a finished video through Remotion. It is a separate tool, not a skill pack — this workflow tells you when to reach for it and how to drive it without breaking the studio rules above.

Repo: `https://github.com/OpenMontageInc/OpenMontage` (AGPL-3.0).
Local checkout: `vendor/openmontage` in this setup repo, symlinked at `~/Documents/agent-projects/openmontage`.

## When to use it
Use it for generated or stock-sourced video where no human shot footage exists: explainers, animated shorts, documentary montages from open archives, avatar spokespeople, clip factories, podcast repurposing, localisation dubbing.

Do not use it to edit the user's own shot footage, to touch an existing Premiere or Resolve project, or to replace a hand-built edit. Those go through `film-video.md`, `premiere-pro.md` or `davinci-resolve.md`.

## Cost and rights gates
- Every provider key in `.env` is optional, but any key present can spend money. Generated video is billed per clip; a one-minute piece can run from about $1 to tens of dollars depending on model.
- Treat a render that calls a paid provider as **Tier 2**: state the provider, the clip count and the expected cost, and get approval first.
- AGPL-3.0. Output is the user's; the code is not. Do not copy its source into another product, and do not present it as the user's own tool.
- Generated footage of real people, brands, voices or copyrighted characters is a rights decision, not a technical one. Flag it before rendering.

## Running it
Always work from the repo root with the project venv, and run sessions inside the repo so its 92 agent skills load:

```bash
cd ~/.config/opencode/vendor/openmontage
source .venv/bin/activate
```

1. Read `AGENT_GUIDE.md`, then `PROJECT_CONTEXT.md`. Do not improvise the production workflow.
2. Check the real capability envelope before promising anything:
   ```bash
   python -c "from tools.tool_registry import registry; import json; registry.discover(); print(json.dumps(registry.provider_menu(), indent=2))"
   ```
   164 tools are registered; only those with `status: available` work. With no API keys that is 49 tools — ffmpeg analysis, local Piper TTS, composition and validation. Everything else needs a key in `.env`.
3. Pick a pipeline from `pipeline_defs/` before doing any work. Read the manifest, then the stage skill in `skills/pipelines/<name>/`.
4. Treat each stage gate as the studio lifecycle: brief → plan → approval → execute → verify → log.

Environment variables already exported in the shell take precedence over `.env`; `lib/env_loader.py` never overwrites them. So `OPENAI_API_KEY` set in the shell is used without writing a secret to disk.

## Install on another machine (handoff to a friend)
The checkout is not committed — `vendor/` is gitignored by design, so a clone of this setup repo does not carry it. Reproduce it with:

```bash
cd ~/.config/opencode
git clone https://github.com/OpenMontageInc/OpenMontage.git vendor/openmontage
cd vendor/openmontage
make setup          # venv via uv, requirements, remotion-composer npm install, piper-tts, .env
```

Prerequisites: Python 3.10+, Node on a patched line (22.23.4+ / 24.22.1+ / 26.12.1+), ffmpeg, `make`. Optional: `make install-dev` for pytest, `make install-gpu` for NVIDIA.
Then add keys to `vendor/openmontage/.env` — copy nothing from another machine's `.env`.
Optional symlink: `ln -s ~/.config/opencode/vendor/openmontage ~/Documents/agent-projects/openmontage`.

## Verification
Never report a video as done on the tool's own claim. OpenMontage self-reviews with ffprobe, frame sampling and audio levels; confirm the artifacts yourself.

- `ffprobe` the master: duration, raster, frame rate, codec, audio layout, colour tags.
- Sample frames at the head, middle and tail, and inspect them — a render can succeed with a black or frozen segment.
- Check loudness and true peak against the delivery spec.
- Check captions for wrong words, truncation and sync drift.
- Report `DONE & VERIFIED` only after the file plays from its delivery location.
