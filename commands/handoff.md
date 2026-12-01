---
description: "Write handoff.md so a fresh session can continue cleanly, instead of compacting a rotting one. Captures goal, current state, files touched, what changed, what failed, next steps."
agent: build
---

Write `handoff.md` in the project root. Fresh session reads it and continues; no `/compact`.

Focus for this handoff: $ARGUMENTS

Sections, in this order, nothing else:

```
# handoff.md
## Goal — what we're actually building
## Current state — where things stand right now
## Files touched — paths + one line each
## What changed — key edits this session
## What failed — dead ends, do NOT retry these
## Next steps — exactly what to do next
```

Rules:

- Only what the next session needs. No history, no narration, no apology.
- Real paths from this session, not invented ones.
- "What failed" is the point of the file: name each dead end and why it died, so the next agent does not spend credits rediscovering it.
- "Next steps" is ordered and concrete — a first action, not a topic.
- Overwrite any existing `handoff.md`. Under ~80 lines.

When the file is written, reply with one line: `handoff.md written. Fresh session: read handoff.md and continue from Next steps.`
