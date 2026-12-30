#!/usr/bin/env bash
# Link the skill into each tool's personal skills folder, so a git pull updates all of them.
#   ./install.sh            Claude Code, Codex and Gemini
#   ./install.sh claude     Claude Code only
#   ./install.sh agents     Codex and Gemini only
set -euo pipefail

name=academic-research
source_dir="$(cd "$(dirname "$0")" && pwd)/skills/$name"
choice="${1:-all}"

link() {
  local target="$1/$name"
  mkdir -p "$1"
  # Never overwrite a real folder, which may hold someone's own edits
  if [ -e "$target" ] && [ ! -L "$target" ]; then
    echo "Skipped $target: a folder is already there"
    return
  fi
  ln -sfn "$source_dir" "$target"
  echo "Linked  $target"
}

case "$choice" in
  all)    link "$HOME/.claude/skills"; link "$HOME/.agents/skills" ;;
  claude) link "$HOME/.claude/skills" ;;
  agents) link "$HOME/.agents/skills" ;;
  *)      echo "Usage: ./install.sh [all|claude|agents]"; exit 1 ;;
esac
