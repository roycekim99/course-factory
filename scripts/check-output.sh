#!/usr/bin/env bash
# Check that a generated course has the fixed structure in templates/. Usage: check-output.sh <course folder>
set -euo pipefail
dir=${1:-}
[ -d "$dir" ] && [ -f "$dir/README.md" ] || { echo "usage: check-output.sh <course folder with a README.md>" >&2; exit 2; }

fail=0
bad() { echo "$1"; fail=1; }
# Drop fenced code so that headings and tags inside examples are not counted.
prose() { awk '{sub(/\r$/,"")} /^[ \t]*```/{f=!f; next} !f' "$1"; }

readme=$(prose "$dir/README.md")
for h in "Learner brief" "Table of contents" "Questions and their home chapter" "Sources"; do
  grep -qx "## $h" <<<"$readme" || bad "README.md: missing '## $h'"
done

shopt -s nullglob
chapters=("$dir"/[0-9][0-9]-*.md)
[ ${#chapters[@]} -gt 0 ] || bad "no chapter files named 01-short-name.md"

numbers=" "
for file in "${chapters[@]}"; do
  name=${file##*/}
  n=$((10#${name%%-*}))
  numbers+="$n "
  grep -qF "]($name)" <<<"$readme" || bad "README.md: table of contents does not link $name"
  prose "$file" | awk -v f="$name" -v n="$n" '
    function bad(m) { print f ": " m; e=1 }
    function close_section() {
      if (sec ~ /^Part / && !checked) bad("\"" sec "\" has no check with a hidden answer")
      if ((sec == "Guess first" || sec == "Chapter quiz") && !hidden) bad("\"" sec "\" has no hidden answer")
    }
    NR == 1 && $0 !~ ("^# Chapter " n ": .") { bad("first line must be \"# Chapter " n ": <title>\"") }
    /^## / {
      close_section(); sec = substr($0, 4); hidden = checked = asked = 0
      if (sec ~ /^Part [0-9]+: ./) parts++; else seen[sec] = ++order
      next
    }
    sec == "" && NR > 1 && NF { intro = 1 }
    /^\*\*Check:\*\*/ { asked = 1 }
    /<details[^>]* open/ { bad("line with an answer that starts open") }
    /<details/ { hidden = 1; if (asked) checked = 1 }
    END {
      close_section()
      if (!intro) bad("say what the reader can do after, above the first section")
      split("The whole picture|The project|Guess first|The whole again|Project finish|Chapter quiz", want, "|")
      for (i = 1; i <= 6; i++) {
        if (!(want[i] in seen)) bad("missing \"## " want[i] "\"")
        else if (seen[want[i]] < last) bad("\"## " want[i] "\" is out of order")
        else last = seen[want[i]]
      }
      if (!parts) bad("no \"## Part 1: ...\" section")
      exit e
    }' || fail=1
  awk '/^## /{on = ($0 ~ /^## The whole picture/)} on && (/^```mermaid/ || /!\[/ || /<svg|<img/){found=1} END{exit !found}' "$file" ||
    bad "$name: \"The whole picture\" has no drawing"
done

# Every linked chapter exists, and every collected question has a home chapter that exists.
while IFS= read -r link; do
  [ -f "$dir/$link" ] || bad "README.md: links to $link, which is not there"
done < <(grep -oE '\]\([0-9][0-9]-[^)#]*\.md' <<<"$readme" | cut -c3- || true)
while IFS= read -r home; do
  [[ $numbers == *" $home "* ]] || bad "README.md: a question's home is '$home', which is not a chapter"
done < <(awk -F'|' '/^## /{on = ($0 == "## Questions and their home chapter")}
  on && $2 ~ /^ *[0-9]+ *$/ { h=$(NF-1); gsub(/ /,"",h); print h }' <<<"$readme")

[ "$fail" = 0 ] && echo "ok: ${#chapters[@]} chapters match the template"
exit "$fail"
