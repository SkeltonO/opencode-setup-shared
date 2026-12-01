---
name: skill-router
description: Use at the start of any non-trivial task, when the task changes direction, or when unsure which skill applies. Picks the right skills from the 464 installed, archived and vendored skills using the project profile and the task text, then loads only those.
---

# Skill router

One index entry instead of 464. Every skill on this machine goes into one
catalogue — the active harness roots, the whole archive (bulk collections
included), the vendored packs (superpowers, caveman, graphify) and the 68
Collective Brain entries — and this skill picks the two or three a task needs.
Same catalogue for OpenCode and Claude Code.

## Run this first

```bash
skill-router detect                 # project profile + the skills that project usually needs
skill-router find "<the actual task>" # ranked candidates, with the exact way to load each
```

Fallback if `skill-router` is not on `PATH`:
`~/.config/opencode/skills/skill-router/scripts/skill-router`

Then load **at most three** and say what you loaded:

```
Skills: project=web-frontend; loading frontend-design, accessibility
```

## The loop

1. **Detect.** One project, one profile. If the working directory is inside a
   project with `.opencode/skill-profile`, that binding wins over the markers.
2. **Classify the task** with the table below, in your own words, and pass that
   wording to `find`. Keywords you would actually type beat category names.
3. **Load by kind.** Active skills go through the harness skill tool. Vendored
   and archived skills are read straight from disk — never restored just to read
   them, and never copied into a skill root.
4. **Work.** Re-run `find` when the task changes shape (debugging turns into
   writing docs). Do not accumulate skills across unrelated phases.

## First skill by intent

| The task is | Load first | Then |
| --- | --- | --- |
| Fix a bug, failing test, weird behaviour | `systematic-debugging` | domain skill for the stack |
| Build a feature from a vague ask | `brainstorming` | `writing-plans`, then `test-driven-development` |
| Write a spec, plan, tickets | `writing-plans` / `prd-writing` | `epic-planning` |
| Review a diff or PR | `code-review` | `requesting-code-review` |
| Prove it works before saying done | `verification-before-completion` | `qa-testing`, `webapp-testing` |
| Understand an unfamiliar codebase | `graphify` | `review-with-blocks` |
| UI, layout, component | `frontend-design` | `accessibility`, `responsive-design` |
| Substantial prose | `humanizer` | `developer-blog-posts`, `documentation-strategy` |
| Cut token spend or verbosity | `caveman` | `llm-cost-control` |
| Ship, deploy, on-call | `runbooks` | `monitoring-and-alerting`, `incident-response` |
| Design or audit a skill, agent, MCP tool | `skill-creator` | `skill-optimizer`, `mcp-builder` |
| Parallel or delegated work | `dispatching-parallel-agents` | `subagent-driven-development` |

The table is the shortcut, not the limit. `find` ranks all 464 catalogued skills,
including the 342 archived ones and the 68 Collective Brain entries that are not
installed.

## Coverage

| Layer | Count | Load |
| --- | --- | --- |
| active (`~/.claude/skills`, `~/.config/opencode/skills`) | 85 | skill tool |
| vendored packs (`vendor/`) | 37 | `read <path>` |
| archive (`skills-archive/`, nested collections included) | 342 | `read <path>` |
| Collective Brain (remote until fetched) | 68 | `cb add`, then read |

```bash
skill-router clusters                  # 13 clusters with counts
skill-router cluster seo               # everything in one cluster
skill-router find "..." --kind archived # search one layer only
skill-router audit                     # what the index costs
```

Archived does not mean unavailable. The file is on disk; reading it is the whole
job. Restore only when you want a skill to auto-trigger from its own description
from now on.

## Loading rules

| Kind | How | Why |
| --- | --- | --- |
| `active` | harness skill tool by name | already indexed, costs nothing extra |
| `vendor` | `read <path>` from `~/.config/opencode/vendor/` | kept out of the index on purpose |
| `archived` | `read <path>` from the archive | same content, zero index cost |
| `remote` | `skill-router cb add <slug>`, then read | downloads into the vendor tree |

- `skill-router path <name>` prints the exact file and the load method.
- Never `skills-restore` unless the user wants a skill to auto-trigger by its own
  description from now on. Reading the file is enough to use it once.
- Vendor packs are shared by OpenCode and Claude Code. One copy, two harnesses.

## Project triggers

`detect` reports the profile and its defaults. Bind explicitly when the markers
are wrong or the repo is unusual:

```bash
skill-router bind web-fullstack docs-writing   # writes .opencode/skill-profile
skill-router detect --json                      # machine-readable
```

Profiles live in `references/projects.json`; triggers and skill lists are data,
not code, so edit them as the work changes. Current set: `web-frontend`,
`web-fullstack`, `backend-service`, `library-package`, `cli-tool`,
`data-notebooks`, `video-media`, `infra-devops`, `agent-config`,
`marketing-site`, `monorepo`, `docs-writing`, `research`.

## Packs

**superpowers** — process methodology, not a library. Load the process skill
*before* the implementation skill: `brainstorming` → `writing-plans` →
`test-driven-development` → `requesting-code-review` →
`finishing-a-development-branch`. Skip the ceremony for one-line changes.

**caveman** — `caveman` / `ultracave` / `megacave` compress output. Code,
commands, paths and errors stay verbatim; never compress security warnings or
irreversible-action confirmations. Work patterns: `investigate-first`,
`lean-build`, `surgical-patch`, `safe-refactor`, `verify-and-stop`.

**graphify** — persistent knowledge graph. Cheap path first:

```bash
graphify extract . --code-only     # AST only, no API key, seconds
graphify query "how does auth reach the db"
graphify god-nodes
```

Full multi-modal extraction (`graphify .`) walks docs, PDFs and images through an
LLM backend: `GRAPHIFY_BACKEND=claude-cli` uses the local Claude Code login, or
point `OPENAI_BASE_URL` at LM Studio. It is worth the cost only for doc/paper/image
corpora or a repo you will query repeatedly.

**Collective Brain** — 68 marketing, brand, design and SEO skills, not installed
by default because they overlap the archive:

```bash
skill-router cb search "technical seo audit"
skill-router cb list --category content
skill-router cb add seo-geo-aeo-audit
```

## Spend context like it is money

- Three skills is the ceiling. A fourth means the task is really two tasks.
- Load on a trigger, never "just in case". A skill that did not change a decision
  was a waste.
- Do not reload a skill already in context. Do not paste a SKILL.md into a
  subagent prompt; give the subagent the path.
- Prefer the project's default skill over a generic one. Prefer the active copy
  over a vendored duplicate — same content, one index entry.
- `skill-router audit` shows the always-on cost and the biggest entries.
  `skill-router doctor` checks broken symlinks, stale catalogue, missing CLIs.

## Report the choice

When the routing matters, one line is enough:

```
Skills: project=backend-service; loading error-handling (intent: retry logic)
```

If nothing fits, say so and proceed without a skill. Silent improvisation is
worse than an honest miss.
