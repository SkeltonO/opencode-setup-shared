# Automation and project knowledge

## Project knowledge layout
For a new project, use:
- `00_ADMIN/brief.md`
- `00_ADMIN/production-plan.md`
- `00_ADMIN/decisions.md`
- `00_ADMIN/change-log.md`
- `00_ADMIN/risk-register.md`
- `00_ADMIN/session-state.md`
- `06_DELIVERY/manifest.md`
- `07_ARCHIVE/dependency-manifest.md`

For Obsidian, use ordinary Markdown and relative links. Do not assume a vault path; ask or discover through approved tools. Keep canonical project facts in the project, not only in chat.

## Retrieval policy
Retrieve the smallest useful context set: current brief, current session state, relevant workflow, relevant app recipe, recent decisions, acceptance criteria. Do not load the entire vault or all old projects. Treat old projects as examples, not authoritative settings for the current project.

## Automation levels
1. Advisory: generate plans, checklists, specs.
2. Assisted: prepare files or settings for human review.
3. Bounded automation: execute known, reversible actions in authorized paths and verify.
4. Consequential automation: require approval for expensive, destructive, external, publishing, or rights-affecting actions.

## Deterministic QA
Prefer small scripts for:
- File existence, extensions, naming and manifest completeness.
- File sizes, hashes/checksums when available.
- Media metadata via installed tools such as `ffprobe` only after verifying availability.
- Image dimensions and colour profile checks when appropriate tools are installed.
- Audio/video duration, frame rate, channel layout and codec validation.
- Project dependency/path scans where safe.
Scripts must be optional, inspectable, bounded to a selected project, and report failures rather than silently correcting files. Never assume a utility is installed; check first.

## State checkpoint
At the end of a long task, update session-state with current stage, completed items, next actions, blockers, pending approvals, files changed, verification, known limitations and a safe resume point.
