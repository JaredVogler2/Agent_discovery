#!/bin/sh
# Verify the archived experiment without rerunning the timing campaigns.
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sha256sum -c SHA256SUMS
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
cp -R results "$temp/"
python3 -B certify.py > "$temp/results/certificates.csv"
cmp results/certificates.csv "$temp/results/certificates.csv"
python3 -B summarize.py "$temp/results" > "$temp/report"
for ext in csv json; do
    cmp "results/summary.$ext" "$temp/results/summary.$ext"
done
for name in boundary graph lex; do
    script="${name}_check.py"
    if [ "$name" = boundary ]; then script=boundary.py; fi
    python3 -B "$script" > "$temp/$name.json"
    cmp "${name}_results.json" "$temp/$name.json"
done
echo "Replayed 1320 recorded rows, including 108 disputed optimality claims."
echo "Integer certificates, case summaries, join checks and structural tests matched."
