#!/bin/sh
# Turn a course folder into a website. Usage: build-site.sh <course folder> <out folder> [--style NAME] [--title TEXT]
set -eu
here=$(cd "$(dirname "$0")" && pwd -P)
# In this repo the renderer is next to scripts/; in an installed skill it is next to this file.
render=$here/render
[ -d "$render" ] || render=$here/../render
exec python3 "$render/build.py" "$@"
