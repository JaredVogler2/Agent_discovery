#!/bin/sh
set -eu
cd "$(dirname "$0")"
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
export MPLCONFIGDIR="$temp" XDG_CACHE_HOME="$temp"
g++ -O3 -std=c++17 solve.cpp -o "$temp/solver"
python3 -B analyze.py "$temp/solver" > results.txt
python3 -B tests.py "$temp/solver" > tests.txt
python3 -B independent.py > independent.txt
python3 -B top.py > top.txt
python3 -B observed.py > observed.txt
python3 -B figure.py > diagnostics.txt
sha256sum -c SHA256SUMS
