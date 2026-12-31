#!/usr/bin/env bash
# Privacy scan and a test install. Run it before every push; CI can run it as is.
# Set PRIVATE_WORDS_FILE to a file of your own private words (one regex per line) to scan for those too.
set -euo pipefail
cd "$(dirname "$0")/.."

mapfile -t files < <(if git rev-parse --git-dir >/dev/null 2>&1; then
  git ls-files -co --exclude-standard; else find . -type f | sed 's|^\./||'; fi)

fail=0
scan() { # label, regex, lines that are allowed
  local hits
  hits=$(grep -InHiE -e "$2" -- "${files[@]}" | grep -vE -e "$3" || true)
  [ -z "$hits" ] || { printf '%s:\n%s\n' "$1" "$hits"; fail=1; }
}
none='^$'
scan "local path" '(/mn[t]/|/hom[e]/[a-z]|/User[s]/[a-z]|/roo[t]/)' "$none"
scan "private network address" '\b(10\.[0-9]+|192\.168|172\.(1[6-9]|2[0-9]|3[01]))\.[0-9]+\.[0-9]+\b' "$none"
scan "email address" '[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}' 'git@github\.com'
# The author's name belongs only in the license and the README.
scan "author name" 'r[o]yce' '^(LICENSE|README\.md):'
if [ -n "${PRIVATE_WORDS_FILE:-}" ]; then
  while IFS= read -r word; do
    [ -z "$word" ] || scan "private word" "$word" "$none"
  done < "$PRIVATE_WORDS_FILE"
fi

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
./install.sh --target "$tmp/dry" --dry-run >/dev/null
[ ! -e "$tmp/dry" ] || { echo "dry run created files"; fail=1; }
./install.sh --target "$tmp/skills" >/dev/null
for dir in skills/*/; do
  name=$(basename "$dir")
  diff -r "$dir" "$tmp/skills/$name" >/dev/null || { echo "install differs: $name"; fail=1; }
  grep -qx "name: $name" "$dir/SKILL.md" || { echo "bad frontmatter: $name"; fail=1; }
done

[ "$fail" = 0 ] && echo "ok: ${#files[@]} files scanned, $(ls "$tmp/skills" | wc -l) skills installed"
exit "$fail"
