#!/usr/bin/env bash
# sync-harness.sh - Apply shared harness configs to local machine
# Usage: ./scripts/sync-harness.sh [harness] [machine]
#   harness: opencode|pi|codex|claude|kimi|t3|hermes|kiro|antigravity|all
#   machine: lenovo|mac

set -euo pipefail
cd "$(dirname "$0")/.."

HARNESS="${1:-all}"
MACHINE="${2:-$(hostname)}"

apply_opencode() {
  local target="$1"
  if [[ "$target" == "mac" ]]; then
    cp opencode-mac.json ~/.config/opencode/opencode.json
  else
    cp opencode.json ~/.config/opencode/opencode.json
  fi
  echo "Applied OpenCode config for $target"
}

apply_pi() {
  mkdir -p ~/.pi/agent
  cp harnesses/shared/pi/settings.json ~/.pi/agent/settings.json
  cp harnesses/shared/pi/mcp.json ~/.pi/agent/mcp.json
  echo "Applied Pi config"
}

apply_codex() {
  mkdir -p ~/.codex
  cp harnesses/shared/codex/config.toml ~/.codex/config.toml
  echo "Applied Codex config"
}

apply_kimi() {
  mkdir -p ~/.kimi-code
  cp harnesses/shared/kimi/config.toml ~/.kimi-code/config.toml
  echo "Applied Kimi config"
}

apply_hermes() {
  mkdir -p ~/.hermes/backups
  [[ -f ~/.hermes/config.yaml ]] && cp ~/.hermes/config.yaml ~/.hermes/backups/config.yaml.bak-$(date +%Y%m%d-%H%M%S)
  if [[ "$MACHINE" == "lenovo" ]]; then
    cp harnesses/lenovo/hermes/config.yaml ~/.hermes/config.yaml
  fi
  echo "Applied Hermes config for $MACHINE"
}

apply_kiro() {
  mkdir -p ~/.kiro
  if [[ "$MACHINE" == "mac" ]]; then
    cp harnesses/mac/kiro/mcp.json ~/.kiro/mcp.json
    echo "Applied Kiro config for Mac"
  else
    echo "Kiro config only for Mac (Lenovo uses T3 Code directly)"
  fi
}

apply_antigravity() {
  mkdir -p ~/.antigravity
  if [[ "$MACHINE" == "mac" ]]; then
    cp harnesses/mac/antigravity/settings.json ~/.antigravity/settings.json
    echo "Applied Antigravity config for Mac"
  else
    echo "Antigravity config only for Mac"
  fi
}

case "$HARNESS" in
  opencode) apply_opencode "$MACHINE" ;;
  pi) apply_pi ;;
  codex) apply_codex ;;
  kimi) apply_kimi ;;
  hermes) apply_hermes ;;
  kiro) apply_kiro ;;
  antigravity) apply_antigravity ;;
  all)
    apply_opencode "$MACHINE"
    apply_pi
    apply_codex
    apply_kimi
    apply_hermes
    apply_kiro
    apply_antigravity
    ;;
  *)
    echo "Unknown harness: $HARNESS"
    exit 1
    ;;
esac

echo "Done. Run 'opencode models' or equivalent to verify."
