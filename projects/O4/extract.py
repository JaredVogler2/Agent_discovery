"""Create complete series in integer micrometres and preserve source citations."""
from collections import Counter
from decimal import Decimal, InvalidOperation
from hashlib import sha256
from pathlib import Path
import csv
import re
import sys
from fetch import codes, source

YEARS = range(1896, 1950)
META = ['Study_Name','Investigators','NOAA_Landing_Page','Dataset_DOI',
        'Authors','Published_Title','Published_Date_or_Year','DOI','Full_Citation']


def extract(data):
    rows = [r.split('\t') for r in data.splitlines() if r and r[0] != '#']
    head = rows.pop(0)
    if head[-1] == '' and all(r[-1] == '' for r in rows):
        head = head[:-1]
        rows = [r[:-1] for r in rows]
    assert head[0] == 'age_CE' and all(x.endswith('_raw') for x in head[1:])
    assert all(len(r) == len(head) for r in rows)
    assert len(set(r[0] for r in rows)) == len(rows)
    raw = {int(r[0]): r[1:] for r in rows}
    names = [k[:-4].strip() for k in head[1:]]
    allowed = {r.split('\t')[0][3:-4].strip() for r in data.splitlines()
               if r.startswith('## ') and r.split('\t')[1].split(',')[0].strip() == 'total ring width'}
    counts = Counter()
    seen = set()
    keep = {}
    for j in sorted(range(len(names)), key=names.__getitem__):
        name = names[j]
        if name not in allowed or not name:
            counts['other'] += 1
        elif names.count(name) > 1:
            counts['ambiguous'] += 1
        else:
            try:
                series = [1000*Decimal(raw[year][j]) for year in YEARS]
            except (KeyError, InvalidOperation):
                counts['missing'] += 1
                continue
            if any(not x.is_finite() or x < 0 for x in series):
                counts['missing'] += 1
                continue
            v = tuple(map(int, series))
            assert tuple(series) == v
            if any(not sum(v[t-4:t]) for t in range(4, len(v))):
                counts['zero'] += 1
            elif v in seen:
                counts['duplicate'] += 1
            else:
                seen.add(v)
                keep[name] = v
    assert sum(counts.values()) + len(keep) == len(names)
    return counts, keep


def main(cache, state):
    with open(state+'-metadata.csv','w') as log, open(state+'-raw.csv','w') as out:
        audit = csv.writer(log)
        writer = csv.writer(out)
        reasons = ['missing','zero','other','ambiguous','duplicate']
        audit.writerow(['code','url','sha256',*reasons,'complete',*META])
        writer.writerow(['code','series',*YEARS])
        n = 0
        for code in codes(state):
            buf = (cache/(code+'.txt')).read_bytes()
            text = buf.decode('utf-8-sig',errors='replace')
            counts, keep = extract(text)
            details = [' | '.join(z.strip() for z in re.findall('^# *'+k+':(.*)$', text, re.M) if z.strip())
                       for k in META]
            audit.writerow([code, source(code), sha256(buf).hexdigest(),
                            *(counts[k] for k in reasons), len(keep), *details])
            if len(keep) >= 13:
                n += 1
                for name, v in keep.items():
                    writer.writerow([code, name, *v])
        print(state, n)
        assert n >= 10


if __name__ == '__main__':
    main(Path(sys.argv[1]), sys.argv[2])
