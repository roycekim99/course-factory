#!/usr/bin/env bash
# Privacy scan and a test install. Run it before every push; CI can run it as is.
# Set PRIVATE_WORDS_FILE to a file of your own private words (one regex per line) to scan for those too.
set -euo pipefail
cd "$(dirname "$0")/.."

mapfile -t files < <(if git rev-parse --git-dir >/dev/null 2>&1; then
  git ls-files -co --exclude-standard; else find . -type f | sed 's|^\./||'; fi | while IFS= read -r f; do [ -L "$f" ] || printf '%s\n' "$f"; done)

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
# The author's name belongs only in the license, the README and the site's home page.
scan "author name" 'r[o]yce' '^(LICENSE|README\.md|site/content/home\.html):'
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

listed=$(grep -oE '"path": "skills/[a-z-]+"' manifest.json | cut -d/ -f2 | tr -d '"' | sort)
[ "$listed" = "$(ls skills | sort)" ] || { echo "manifest.json does not list exactly the folders in skills/"; fail=1; }
for f in onboarding/questions.md styles/default.yaml templates/chapter.md examples/git-basics/README.md check-output.sh; do
  [ -f "$tmp/skills/course-builder/$f" ] || { echo "not installed: course-builder/$f"; fail=1; }
done
./scripts/check-output.sh examples/git-basics >/dev/null || { echo "the example does not match the template"; fail=1; }

# Text, muted and accent colours must reach 4.5:1 on both backgrounds in every preset.
for f in styles/default.yaml styles/presets/*.yaml; do
  awk -v f="$f" '
    function lin(h,  v) { v = (index("0123456789abcdef", substr(h,1,1))*16 + index("0123456789abcdef", substr(h,2,1)) - 17) / 255
      return v <= 0.04045 ? v/12.92 : ((v+0.055)/1.055)^2.4 }
    function lum(h) { return 0.2126*lin(substr(h,2,2)) + 0.7152*lin(substr(h,4,2)) + 0.0722*lin(substr(h,6,2)) }
    function ratio(a, b,  x, y, t) { x = lum(a); y = lum(b); if (x < y) { t = x; x = y; y = t } return (x+0.05)/(y+0.05) }
    /^(light|dark):/ { mode = $1 }
    /^  (background|surface|text|muted|accent):/ { k = $1; v = $2; gsub(/"/, "", v); c[mode k] = tolower(v) }
    END {
      split("light: dark:", m, " "); split("text: muted: accent:", fg, " "); split("background: surface:", bg, " ")
      for (i in m) for (j in fg) for (k in bg)
        if (!c[m[i] fg[j]] || !c[m[i] bg[k]] || ratio(c[m[i] fg[j]], c[m[i] bg[k]]) < 4.5) {
          print f ": low contrast or missing: " m[i] " " fg[j] " on " bg[k]; e = 1 }
      exit e
    }' "$f" || fail=1
done

[ "$fail" = 0 ] && echo "ok: ${#files[@]} files scanned, $(ls "$tmp/skills" | wc -l) skills installed"
exit "$fail"
