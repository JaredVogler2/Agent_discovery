#!/bin/sh
set -eu
cd "$(dirname "$0")"
cache=$(mktemp -d)
trap 'rm -rf "$cache"' EXIT
export MPLCONFIGDIR="$cache" XDG_CACHE_HOME="$cache" OPENBLAS_NUM_THREADS=1
python3 -B inputs.py
python3 -B compute.py > results.txt
python3 -B independent.py
python3 -B compare.py > compare.txt
python3 -B circle.py > circle.txt
python3 -B inactive.py > inactive.txt
python3 -B figure.py > figure.txt
sha256sum -c SHA256SUMS
