#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
SKILLS_SRC="$REPO_ROOT/codex/skills"
CODEX_HOME_DIR="${CODEX_HOME:-$HOME/.codex}"
SKILLS_DST="$CODEX_HOME_DIR/skills"

mkdir -p "$SKILLS_DST"

for skill_dir in "$SKILLS_SRC"/*; do
  [[ -d "$skill_dir" ]] || continue
  skill_name="$(basename "$skill_dir")"
  target="$SKILLS_DST/$skill_name"

  if [[ -L "$target" || -d "$target" ]]; then
    rm -rf "$target"
  fi

  ln -s "$skill_dir" "$target"
  echo "Installed skill: $skill_name -> $target"
done

echo "Done. Restart Codex session if skills were not visible before."
