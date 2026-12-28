"""Retain only anonymous fields for release cohorts, excluding bridge IDs."""
from collections import defaultdict
import csv, gzip, hashlib, io, sys, time
from pathlib import Path
from urllib.request import urlopen

fields = dict(owner=(153,154), built=(157,160), material=(202,202),
              length=(223,228), deck=(259,259), routine=(287,290),
              nominal=(291,292), rebuilt=(362,365), type=(366,366),
              surface=(367,369))


def read(cache, state, year, log):
    filename = f'{state}{year%100:02d}.txt'
    path = cache / filename
    url = f'https://www.fhwa.dot.gov/bridge/nbi/{year}/{filename}'
    if not path.exists():
        for attempt in range(4):
            try:
                with urlopen(url, timeout=100) as res:
                    data = res.read()
                    assert len(data) > 8000000
                path.write_bytes(data)
                break
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(3)
    raw = path.read_bytes()
    table = defaultdict(list)
    for row in raw.split(b'\n'):
        row = row.rstrip(b'\r')
        if not row.strip():
            continue
        assert len(row)>=374, (filename,len(row))
        table[row[3:18]].append(tuple(row[i-1:j].decode('ascii') for i,j in fields.values()))
    log.writerow([url, hashlib.sha256(raw).hexdigest(),sum(map(len,table.values())),
                  len(table),sum(len(x)>1 for x in table.values())])
    return table


def main(cache):
    cache.mkdir(parents=True, exist_ok=True)
    out=io.StringIO()
    panel=csv.writer(out)
    panel.writerow(['state','era','id','offset','copies',*fields])
    with open('files.csv','w',newline='') as dst:
        log=csv.writer(dst)
        log.writerow(['url','sha256','rows','ids','duplicate_ids'])
        for state in ['OH','PA']:
            for era in (2012,2019):
                first=read(cache,state,era,log)
                cohort=sorted(k for k,v in first.items() if len(v)==1 and v[0][4]=='5')
                for offset in range(7):
                    tab=read(cache,state,era+offset,log) if offset else first
                    for i,k in enumerate(cohort):
                        v=tab.get(k,[])
                        panel.writerow([state,era,i,offset,len(v),
                                        *(v[0] if len(v)==1 else ['']*len(fields))])
    Path('panel.csv.gz').write_bytes(gzip.compress(out.getvalue().encode(),mtime=0))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
