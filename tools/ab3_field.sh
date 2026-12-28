#!/bin/sh
# Supply directory of Cloudnet products from projects/AB3/retrieve.py.
set -eu
data=$(realpath "$1")
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
git clone -q --no-hardlinks --no-checkout "$(git rev-parse --show-toplevel)" "$tmp/src"
cd "$tmp/src"
git checkout -q --detach HEAD
git rev-parse HEAD
cd projects/AB3
python3 -B - "$data" <<'PY'
from pathlib import Path
from hashlib import sha256
from csv import DictReader
import sys
rows=list(DictReader(open('cloudnet.csv')))
assert len(rows)==180
for r in rows:
    assert sha256((Path(sys.argv[1])/r['filename']).read_bytes()).hexdigest()==r['checksum']
PY
python3 -B field.py "$data" > field.txt
python3 -B field_check.py "$data"
python3 -B certificate.py > certificate.txt
python3 -B pool.py "$data" > pool.txt
git diff --exit-code --stat HEAD -- .
echo 'Jülich field replay passed'
