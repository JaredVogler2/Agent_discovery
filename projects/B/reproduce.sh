#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 study.py
python3 replicate.py
python3 analyze.py > results.txt
cat results.txt
python3 check_ma.py
python3 check_extension.py > extension.txt
cat extension.txt
sha256sum -c SHA256SUMS
