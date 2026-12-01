# OpenCode setup

My OpenCode configuration, kept here so it can be versioned, restored on another
machine, and improved with other people.

## Layout

| Path | What it is |
| --- | --- |
| `AGENTS.md` | Global rules: voice (caveman), humanizer, graphify, automatic skill routing, always-on rules |
| `opencode.json` | Providers and MCP servers. API keys are `{env:VAR}`, never committed |
| `context/`, `templates/`, `commands/` | On-demand rules, project template, custom commands |
| `skills/` | Active skills, one folder each |
| `skills/skill-router/` | Router: indexes every skill and ranks them against a task |
| `skills-archive/` | Skills kept but not loaded |
| `packs/studio-production/` | Working copy of the production skill — edit here, then copy to `~/.opencode/skills/studio-production` |
| `plugins/`, `scripts/` | Local plugins and helper scripts (`verify-grade.py`) |

`vendor/` is deliberately not committed: those packs (superpowers, caveman,
graphify, taste-skill) live in their own repos and are installed, not vendored.

## Secrets

Commit no keys. Providers read them from the environment:

```bash
export ANTHROPIC_API_KEY=...
export OPENAI_API_KEY=...
export GOOGLE_API_KEY=...
export DEEPSEEK_API_KEY=...
export MOONSHOT_API_KEY=...
export NVIDIA_API_KEY=...
export BAI_API_KEY=...
```

`service.json` (local server password) and `backups/` are gitignored for the
same reason. Locally, the real keys stay in `opencode.json` and that file is
marked `git update-index --skip-worktree`, so the committed copy keeps the
placeholders while the working copy keeps working.

## Backup and rollback

Manual, on demand. Two copies: GitHub (`origin`) and a bare mirror on the
external drive at `/Volumes/MAG UNO/opencode-backup.git`.

```bash
scripts/backup.sh                        # commit if needed, push to both
scripts/restore.sh                       # list the last 15 states
scripts/restore.sh <sha>                 # roll back to one, as a normal commit
scripts/restore.sh --from-drive <sha>    # roll back from the drive if GitHub is gone
```

A rollback is an ordinary commit, so it pushes without a force push and can be
undone the same way. Rollback does not touch files git never tracked, and does
not restore `opencode.json` while it is marked skip-worktree (the script says so).

## Improving the production skill

`packs/studio-production/` is a plain copy. Change it in a branch, open a PR,
and when it is good: `cp -R packs/studio-production/. ~/.opencode/skills/studio-production/`.

## Skill routing

```bash
skill-router find "match lightroom develop settings to exported jpgs"
skill-router catalog   # rebuild after adding or moving a skill
```
