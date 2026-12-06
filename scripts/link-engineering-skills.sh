#!/usr/bin/env bash
set -euo pipefail

ROOT="$HOME/.config/opencode/skills"
TARGETS=(
  "$HOME/.agents/skills" "$HOME/.claude/skills"
  "$HOME/.codex/skills" "$HOME/.pi/agent/skills"
)
SKILLS=(
  agent-tool-design api-design api-security code-review contract-testing
  dependency-upgrades error-handling llm-evals performance-optimization
  performance-profiling property-testing security-baseline sharp-edges
  static-analysis systematic-debugging
  full-send sol-loop file-pr babysit-pr leaving-pr-comments
)

for target_root in "${TARGETS[@]}"; do
  mkdir -p "$target_root"
done

for skill in "${SKILLS[@]}"; do
  source="$ROOT/$skill"
  if [[ ! -f "$source/SKILL.md" ]]; then
    printf 'Missing source skill: %s\n' "$source" >&2
    exit 1
  fi
  for target_root in "${TARGETS[@]}"; do
    target="$target_root/$skill"
    if [[ -L "$target" && "$(cd "$(dirname "$target")" && realpath "$target")" == "$(cd "$(dirname "$source")" && realpath "$source")" ]]; then
      continue
    fi
    if [[ -e "$target" || -L "$target" ]]; then
      if [[ -f "$target/SKILL.md" ]]; then
        continue
      fi
      printf 'Existing skill path is not readable: %s\n' "$target" >&2
      exit 1
    fi
    ln -s "$source" "$target"
  done
done

printf 'Verified %s engineering and pull-request skills across %s harness roots.\n' "${#SKILLS[@]}" "${#TARGETS[@]}"
