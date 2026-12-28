"""Freeze SWIR measurements from the pinned USGS v7 archive mirror."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import math
from pathlib import Path
import sys
import time
from urllib.parse import quote
from urllib.request import urlopen

BASE = ('https://raw.githubusercontent.com/Skylar-TyZhang/EX-spec/'
        '06598564cd6cb19cfd3663cb732f759c821bd83c/ASCIIdata/ASCIIdata_splib07a/')
AXIS = 'splib07a_Wavelengths_ASD_0.35-2.5_microns_2151_ch.txt'


def fetch(name):
    local = root / name
    url = BASE+quote(('' if name == AXIS else 'ChapterM_Minerals/')+name)
    if not local.exists():
        for k in range(4):
            try:
                buf = urlopen(url, timeout=40).read()
                local.write_bytes(buf)
                break
            except OSError:
                if k == 3:
                    raise
                time.sleep(2**k)
    return local.read_bytes()


def parse(name, buf):
    title, *lines = buf.decode('ascii').splitlines()
    values = [v.strip() for v in lines if v.strip()]
    assert len(values) == 2151, (name, len(values))
    return title.strip(), values


if __name__ == '__main__':
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=True)
    prefix = 'transfer-' if len(sys.argv) > 2 else ''
    with open('transfer.csv' if prefix else 'selection.csv') as f:
        rows = list(csv.DictReader(f))
    names = [AXIS]+[r['filename'] for r in rows]
    with ThreadPoolExecutor(3) as pool:
        files = dict(zip(names, pool.map(fetch, names)))
    with open(prefix+'audit.csv', 'w') as log, open(prefix+'reflectance.csv', 'w') as f:
        writer, audit = csv.writer(f), csv.writer(log)
        audit.writerow(['name','title','sha256'])
        writer.writerow(['role','class','specimen',*range(2094,2407)])
        for name, buf in files.items():
            title, v = parse(name, buf)
            audit.writerow([name,title,hashlib.sha256(buf).hexdigest()])
            if name == AXIS:
                assert all(abs(1000*float(s)-i) < .01 for i,s in enumerate(v, 350))
                continue
            row = next(r for r in rows if r['filename'] == name)
            blob = b'blob %d\0'%len(buf)+buf
            assert hashlib.sha1(blob).hexdigest() == row['git_blob']
            y = v[2094-350:2407-350]
            assert all(math.isfinite(float(s)) and float(s)>=0 for s in y), name
            writer.writerow([row['role'],row['class'],row['specimen'],*y])
