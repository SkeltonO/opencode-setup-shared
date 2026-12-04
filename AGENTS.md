# Opencode — global rules

Only what's specific to Opencode lives here. Everything else loads on demand from `context/`.

## Session defaults
On in every session. No routing, no asking.

- **Caveman is the default voice.** Answer first, no preamble, no filler. Every technical fact, path, number and error survives; code, commands and quoted output stay verbatim. It stays on until you say "normal mode" or "stop caveman". Rules: `vendor/caveman/skills/caveman/SKILL.md`.
- **Humanizer runs on all prose**, not just the long pieces. Caveman sets the length and shape; humanizer keeps the wording human. Load the skill when the text is long enough that the specific banned patterns matter, otherwise apply it from memory.
- **Graphify answers questions about a codebase, when a graph exists.** If `graphify-out/graph.json` is present, `graphify query "<question>"` before grepping or reading files, and `graphify explain` / `graphify path` for a single node or connection. No graph: answer with normal tools and say a graph could be built — never build one unasked. Code extraction is local; docs run on LM Studio (`vendor/README.md` has the env). CLI at `~/.local/bin/graphify`.

## Skills

Loaded automatically. Never ask whether to load one.

- **Start of every task, and again when it changes direction:** run `skill-router find "<the task in one line>"` before the first real tool call, load the top match(es) — three at most — and print one line, `Skills: a, b`. Nothing worth loading: say `Skills: none` and carry on.
- **The table wins when it disagrees with the router.** These are the tasks the router keeps missing:

  | Task | Load |
  | --- | --- |
  | photo, Lightroom, Capture One, RAW/ARW/DNG, cull, develop, grade, export stills | `photography`, then `studio-production` |
  | video, Premiere, Resolve, timeline, transcript, captions, B-roll, render | `video`, then `edit-video`, `captions`, `broll`, `music-and-sound`, `youtube-export` |
  | generate a video from scratch, no footage, explainer, animated short, trailer, avatar, podcast repurpose, dub | `openmontage`, then `studio-production` |
  | design, brand, layout, Figma, motion graphics | `design`, `motion-overlays` |
  | client delivery, QC, manifest, multi-track production | `studio-production` |

- **A skill's checks are part of the job.** When it says verify each item or stop for a decision, do that before reporting done. Photo grade work is not done until `scripts/verify-grade.py --refs "<exported jpgs>"` exits 0.
- **Background on routing:** `skills/skill-router/SKILL.md`, including why vendored packs are read by path instead of indexed.

## Always on
- **Read before writing.** Match the file's existing style; don't impose a new pattern on a codebase that already has one.
- **Smallest change that solves it.** No speculative abstractions, no unused helpers, no unrequested refactors.
- **Check the manifest before adding a dependency.** Ask before installing.
- **No placeholders.** `TODO`, `pass`, fake data, and stubs are not finished work. Say what's missing instead.
- **Leave the repo clean.** No scratch files, debug prints, or commented-out code.
- **New project:** `new-project <name>` scaffolds `~/Documents/agent-projects/<name>` from `templates/project`, then commits it.
- Mac, Apple silicon, zsh. Prefer dedicated file tools over shell; fall back to shell when needed. Shared files: Markdown, kebab-case.
- Local models via LM Studio at `http://localhost:1234/v1`. Heavy work goes to a paid API.

## Load on demand
Read the file only when its trigger is true. Don't load them up front.

| File | Read it when |
| --- | --- |
| `context/writing.md` | writing or editing prose longer than a few sentences, and you need the specific banned patterns rather than a full `humanizer` call |
| `context/trio.md` | dispatching work to Claude Code or pi, continuing a bus run, or reading `merged.md` output |
