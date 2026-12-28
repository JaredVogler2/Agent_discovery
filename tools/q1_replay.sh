#!/bin/sh
# Explicit network replay for Q1, never called by the offline runner.
set -eu
root=$(git rev-parse --show-toplevel)
ref=$(git rev-parse HEAD)
echo "$ref"
tmp=$(mktemp -d)
trap 'python3 -c "import shutil,sys; shutil.rmtree(sys.argv[1])" "$tmp"' EXIT
git clone --quiet --no-hardlinks --no-checkout "$root" "$tmp/snapshot"
cd "$tmp/snapshot"
git checkout --quiet --detach "$ref"
cd projects/Q1
python3 -B retrieve.py inputs > "$tmp/inputs.sha256"
cmp "$tmp/inputs.sha256" curves.sha256
python3 -B connect.py > "$tmp/connect.txt"
cmp "$tmp/connect.txt" connect.txt
python3 -B pair_check.py > "$tmp/pair_check.txt"
cmp "$tmp/pair_check.txt" pair_check.txt
python3 -B search.py > "$tmp/primary.txt"
cmp "$tmp/primary.txt" primary.txt
python3 -B follow.py
python3 -B check.py > "$tmp/boundary.txt"
cmp "$tmp/boundary.txt" boundary.txt
python3 -B spread.py
python3 -B witness_check.py
python3 -B figure.py
git diff --exit-code HEAD --stat -- .
echo 'Q1 checked'

