#!/bin/sh
# Isolated outputs. No remote calls or writes to archived inputs.
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
sha256sum -c SHA256SUMS
python3 stress/check.py > "$out/stress.txt"
diff -u stress/output.txt "$out/stress.txt"
python3 prefix_check.py > "$out/prefix.json"
diff -u prefix_results.json "$out/prefix.json"
python3 terrain_check.py > "$out/terrain.json"
diff -u terrain_results.json "$out/terrain.json"
echo 'Review checks passed.'
if [ "${1:-}" = "--with-archive" ]; then
    cd ../alternating-extrema
    sha256sum -c SHA256SUMS
    python3 replay_csv.py
    python3 ah1_verify.py --input .. --field-smt --out "$out/archive"
    cmp results/witnesses.csv "$out/archive/witnesses.csv"
    python3 - results/summary.json "$out/archive/summary.json" <<'PY'
import json
from pathlib import Path
import sys
expected, actual = [json.loads(Path(f).read_text()) for f in sys.argv[1:]]
for key in ('python', 'numpy', 'z3'):
    if expected[key] != actual[key]:
        print(key, 'archived', expected[key], 'current', actual[key])
    expected.pop(key)
    actual.pop(key)
if expected != actual:
    raise SystemExit('Archive results differ')
print('Archive witnesses and summary metrics reproduced.')
PY
fi
