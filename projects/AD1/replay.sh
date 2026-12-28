#!/bin/sh
set -eu
cd "$(dirname "$0")"
cache=$(mktemp -d)
trap 'rm -rf "$cache"' EXIT
export MPLCONFIGDIR="$cache" XDG_CACHE_HOME="$cache"
python3 -B generate.py
python3 -B analyze.py > results.txt
python3 -B independent.py > independent.txt
python3 -B compare.py > compare.txt
python3 -B breadth.py > breadth.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
