#!/bin/sh
# check.sh <base url> <commit> staging|prod: what a visitor gets from outside. The query skips any cache.
set -eu
base=$1
sha=$2
stage=$3
get() { curl -fsS --max-time 20 --retry 12 --retry-delay 5 --retry-all-errors "$@"; }
fail() { echo "check failed: $*" >&2; exit 1; }

[ "$(get "$base/healthz?c=$sha")" = "$sha" ] || fail "the running build is not $sha"
home=$(get "$base/?c=$sha")
echo "$home" | grep -q "Course factory" || fail "home page text"
pages=$(echo "$home" | grep -o 'href="[a-z-]*\.\(html\|css\)"' | cut -d'"' -f2 | sort -u)
[ -n "$pages" ] || fail "no pages linked"
for page in $pages; do
  get -o /dev/null "$base/$page?c=$sha"
done
headers=$(get -D - -o /dev/null "$base/?c=$sha")
robots=$(get "$base/robots.txt?c=$sha")
if [ "$stage" = staging ]; then
  echo "$headers" | grep -qi '^x-robots-tag: noindex' || fail "staging can be indexed"
  echo "$robots" | grep -qx 'Disallow: /' || fail "robots.txt"
else
  echo "$headers" | grep -qi '^x-robots-tag: noindex' && fail "prod is marked noindex"
  echo "$robots" | grep -qx 'Allow: /' || fail "robots.txt"
fi
echo "ok: $base $stage, home and $(echo "$pages" | wc -l) linked files"
