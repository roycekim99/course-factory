#!/usr/bin/env bash
# Copy (or link) the course skills into an agent skills folder.
set -euo pipefail

usage() {
  cat <<USAGE
usage: ./install.sh [--target DIR] [--link] [--force] [--dry-run]
  --target DIR  skills folder to install into (default: ~/.claude/skills)
  --link        symlink instead of copy, so 'git pull' updates the skills
  --force       replace skills of the same name that are already there
  --dry-run     print what would happen and change nothing
USAGE
}

src="$(cd "$(dirname "$0")" && pwd -P)/skills"
target="$HOME/.claude/skills"
link=0 force=0 dry=0

while [ $# -gt 0 ]; do
  case "$1" in
    --target) [ $# -ge 2 ] && [ -n "$2" ] || { echo "--target needs a folder" >&2; exit 2; }
              target=$2; shift ;;
    --link) link=1 ;;
    --force) force=1 ;;
    --dry-run) dry=1 ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; exit 2 ;;
  esac
  shift
done

if [ -d "$target" ] && [ "$(cd "$target" && pwd -P)" = "$src" ]; then
  echo "the target is this repo's own skills folder, nothing to do" >&2
  exit 2
fi

run() { if [ "$dry" = 1 ]; then echo "would run: $*"; else "$@"; fi; }

run mkdir -p "$target"
skipped=0
for dir in "$src"/*/; do
  name=$(basename "$dir")
  dest="$target/$name"
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    if [ "$force" = 0 ]; then
      echo "skipped $name: $dest already exists (use --force to replace it)" >&2
      skipped=1
      continue
    fi
    run rm -rf "$dest"
  fi
  if [ "$link" = 1 ]; then run ln -s "${dir%/}" "$dest"; else run cp -RL "${dir%/}" "$dest"; fi
  [ "$dry" = 1 ] || echo "installed $name -> $dest"
done
exit "$skipped"
