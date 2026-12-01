# Agent bus (trio)

Loaded on demand. Dispatch tasks to Claude Code and pi, and continue their sessions, through the shared bus:

```bash
TRIO_SELF=opencode ~/.local/bin/trio run "<task>" --dir "$PWD" --agents claude,pi --rounds 2
TRIO_SELF=opencode ~/.local/bin/trio send claude "<message>" --run <run-id>
~/.local/bin/trio show <run-id>
```

- Runs are stored under `~/.agent-bus/runs/<run-id>/`. `merged.md` has the answers.
- Read-only by default. Use `--allow-writes` only when the user has explicitly approved edits in that directory.
- `TRIO_SELF=opencode` keeps the bus attribution correct.
- Nested dispatch works, but don't call `trio run --agents opencode` from inside OpenCode. It recurses.
- Free Zen models work here. Suggest `--model-opencode opencode/deepseek-v4.1-flash-free` when a model is needed.
