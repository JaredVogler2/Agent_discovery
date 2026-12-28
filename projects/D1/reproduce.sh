#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 enumerate.py
python3 verify.py
python3 analyze.py > results.txt
cat results.txt
sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3
sha256sum -c SHA256SUMS
