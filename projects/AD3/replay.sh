#!/bin/sh
set -eu
cd "$(dirname "$0")"
cache=$(mktemp -d)
trap 'rm -rf "$cache"' EXIT
export MPLCONFIGDIR="$cache" XDG_CACHE_HOME="$cache"
python3 -B field.py > field.txt
python3 -B check.py > check.txt
python3 -B simulate.py > simulation.txt
python3 -B saturation.py > saturation.txt
python3 -B independent.py > independent.txt
python3 -B compare.py > compare.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
