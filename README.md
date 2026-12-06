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
The curated engineering and PR workflow skills are versioned as shared sources;
the remaining skill tree continues to follow the local archive workflow.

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

## Shared with a collaborator

This setup has two remotes:

| Remote | Repo | Purpose |
| --- | --- | --- |
| `origin` | `SkeltonO/opencode-setup` | Personal. Machine-specific work lands here first. |
| `shared` | `SkeltonO/opencode-setup-shared` | Worked on together. Invite-only. |

`main` tracks `origin`. To send work to the shared repo:

```bash
git push shared main                      # publish what is on main
git pull shared main                      # pick up your collaborator's work
git fetch shared && git log main..shared/main --oneline   # what they changed
```

Pull before you push. Nothing here rewrites history, so a bad change is undone
with a normal revert commit.

A collaborator starts with:

```bash
git clone https://github.com/SkeltonO/opencode-setup-shared.git ~/.config/opencode
```

Then follow **Fresh machine install** below. `vendor/`, `backups/` and
`service.json` never travel through git, so a clone is never a working install
on its own.

## Engineering skills across harnesses

The curated engineering set includes 15 engineering skills and five PR
workflow skills. After cloning or pulling, run `scripts/link-engineering-skills.sh`
to make their shared sources available to Codex, Claude, Gemini/Hermes, and Pi.
The script preserves existing readable skill directories.

## Fresh machine install

After cloning into `~/.config/opencode`:

```bash
# 1. Vendored packs — not in git, by design.
cd ~/.config/opencode && mkdir -p vendor
git clone https://github.com/obra/superpowers.git vendor/superpowers
git clone https://github.com/JuliusBrussee/caveman.git vendor/caveman
git clone https://github.com/Graphify-Labs/graphify.git vendor/graphify
git clone https://github.com/Leonxlnx/taste-skill.git vendor/taste-skill
git clone https://github.com/OpenMontageInc/OpenMontage.git vendor/openmontage
cd vendor/openmontage && make setup
.venv/bin/pip install "opentelemetry-api==1.45.0"

# 2. ffmpeg with text and subtitle filters. homebrew-core ffmpeg is the minimal
#    build and cannot burn in captions at all.
brew install ffmpeg-full && brew link --overwrite ffmpeg-full
ffmpeg -hide_banner -filters | grep -E " (drawtext|subtitles|ass) "

# 3. Skill index, then check what the machine can actually do.
skill-router catalog --refresh
skill-router doctor
```

`opencode.json` ships with `{env:VAR}` placeholders. Export the keys you have
(see **Secrets**) or the MCP servers that need them will not start.

If you keep real keys in the local `opencode.json`, mark it so a commit cannot
pick them up:

```bash
git update-index --skip-worktree opencode.json
```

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
