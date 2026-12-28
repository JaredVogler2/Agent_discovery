#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1
python3 -B retrieve.py
python3 -B qc.py > qc.txt
python3 -B analyze.py > summary.txt
python3 -B independent.py > independent.txt
python3 -B compare.py > comparison.txt
python3 -B joint.py > joint.txt
python3 -B independent.py joint > joint_grid.txt
python3 -B controls.py > controls.txt
python3 -B independent.py audit > audit.txt
python3 -B retry.py > retry.txt
python3 -B mem_check.py > mem_check.txt
XDG_CACHE_HOME="$(mktemp -d)" MPLCONFIGDIR="$(mktemp -d)" python3 -B figure.py
