#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 phase.py
python3 replicate.py
python3 inverse.py > results.txt
python3 sensitivity.py > sensitivity.txt
cat sensitivity.txt
cat results.txt
sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3
sha256sum -c SHA256SUMS
