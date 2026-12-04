---
name: openmontage
description: "Generate a finished video end to end with the installed OpenMontage system — research, script, footage, narration, captions, render. Use whenever the user asks to make, produce, generate or render a video and no human-shot footage exists: 'make a video', 'make me a 60-second explainer', 'animated short', 'documentary montage', 'trailer', 'promo video', 'product explainer', 'video from a blog post or URL', 'website to video', 'podcast clip', 'repurpose this episode', 'talking head', 'avatar spokesperson', 'AI presenter', 'clip factory', 'dub this video', 'localise/subtitle a video in another language', 'turn this article into a video', 'make a video about X'. Also use when the user names a generation provider in a production context — Veo, Kling, Seedance, Hailuo, MiniMax, Wan, Runway, Pika, FLUX, Nano Banana, Seedream, ElevenLabs, Suno, HeyGen, HyperFrames, Remotion, Piper. Triggers on OpenMontage itself, its pipelines (cinematic, animation, documentary-montage, explainer, avatar-spokesperson, character-animation, clip-factory, podcast-repurpose, localization-dub, screen-demo, hybrid, talking-head), and on a request for a rendered MP4 with captions and music. Do not use for editing the user's own shot footage or an existing Premiere/Resolve project — that is film-video, premiere-pro or davinci-resolve."
metadata:
  version: 1.0.0
  domain: creative-production
  workflow: packs/studio-production/workflows/openmontage.md
---

# OpenMontage

An installed agentic video production system. It produces a real file: script, assets, narration, captions, music, render. It is a separate checkout, not a library — drive it from its own root.

Read `packs/studio-production/workflows/openmontage.md` for the full contract, cost and rights gates, and the macOS fixes. This file is the trigger surface; that one is the detail.

## Location
```bash
cd ~/.config/opencode/vendor/openmontage    # symlinked at ~/Documents/agent-projects/openmontage
source .venv/bin/activate
```

## Before promising anything
Check what actually works on this machine. 164 tools are registered; with no API keys only ~49 are available (ffmpeg analysis, local Piper TTS, composition, validation). Everything else needs a key in `.env`.

```bash
python -c "from tools.tool_registry import registry; import json; registry.discover(); print(json.dumps(registry.provider_menu(), indent=2))"
```

## How to work
1. Read `AGENT_GUIDE.md` and `PROJECT_CONTEXT.md` first. Do not improvise the pipeline.
2. Pick a pipeline from `pipeline_defs/` before any work. Then read its manifest and the stage skill in `skills/pipelines/<name>/`.
3. Run the stages as studio lifecycle gates: brief → plan → approval → execute → verify → log.
4. Sessions started inside the repo also load its 92 `.agents/skills`; outside the repo, read them by path when a stage needs one.

## Gates that are not optional
- **Cost.** Any render calling a paid provider is Tier 2. State provider, clip count and expected cost, get approval, then render. A minute can cost $1 or $50 depending on model.
- **Rights.** Likeness, brands, voices and copyrighted characters are decisions, not defaults. Flag before rendering.
- **AGPL-3.0.** Output is the user's. The source is not — never fold it into something sold as the user's own.

## Never report done on the tool's word
OpenMontage self-reviews with ffprobe and frame sampling. Confirm it yourself: probe the master, sample head/middle/tail frames and look at them, check loudness and true peak, check captions for wrong words and drift. Then `DONE & VERIFIED`, or say what is unverified.

## Current machine state
`opentelemetry-api==1.45.0` is pinned (fastapi 0.162+ breaks on 1.46) and `ffmpeg-full` is required for `drawtext`/`subtitles` — without it captions silently do not render. Verify with `ffmpeg -hide_banner -filters | grep -E "drawtext|subtitles"` before trusting any captioned output.
