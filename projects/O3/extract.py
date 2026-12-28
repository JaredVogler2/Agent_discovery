"""Reduce a historical inventory to anonymous circular gaps and residuals."""
import csv,sys,hashlib
from decimal import Decimal
from pathlib import Path
from urllib.request import urlopen
from collections import Counter,defaultdict

REV='2c29ce8198eea544cf6ee073ff87e0cf34559255'
ROOT='https://raw.githubusercontent.com/davidmegginson/ourairports-data/'+REV+'/'
S=10**9
C=180*S


def source(cache,name):
    path=cache/('https_'+name)
    url=ROOT+name+'.csv'
    if not path.exists():
        with urlopen(url,timeout=80) as src:
            path.write_bytes(src.read())
    print(url,hashlib.sha256(path.read_bytes()).hexdigest())
    with path.open(encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f)


def angle(text):
    if not text:
        return None
    x=Decimal(text)*S
    assert int(x)==x
    return int(x)


def row(record):
    p,q=(angle(record[k+'_heading_degT']) for k in ('le','he'))
    if any(x is None or not 0<=x<=2*C for x in (p,q)):
        return None
    diff=(q-p)%(2*C)-C
    if abs(diff)>S:
        return None
    return p%C,diff


def reduce_site(values,origin):
    cells=[]
    for x,d in values:
        b=(x-origin*S+5*S)//(10*S)*10*S
        offset=x-origin*S-b
        cells.append((b%C,offset,d))
    cells.sort()
    if len(set(x[0] for x in cells))!=len(cells):
        return None
    items=[((cells[(i+1)%len(cells)][0]-c)%C//S,e,d) for i,(c,e,d) in enumerate(cells)]
    assert sum(x[0] for x in items)==180
    return min(tuple(items[i:]+items[:i]) for i in range(len(items)))


def main(cache):
    cache.mkdir(parents=True,exist_ok=True)
    sites={r['id'] for r in source(cache,'airports') if r['type'] in ['large_airport','medium_airport','small_airport']}
    groups=defaultdict(list)
    for r in source(cache,'runways'):
        if r['airport_ref'] in sites and r['closed']=='0' and int(r['length_ft'] or 0)>=2000:
            groups[r['airport_ref']].append(row(r))
    print('type eligible',len(sites),'with length-status eligible records',len(groups))
    with open('geometry.csv','w',newline='') as dst:
        out=csv.writer(dst)
        out.writerow(['origin','site','gaps_deg','offset_ndeg','reciprocal_error_ndeg'])
        for origin in [0,5]:
            status=Counter()
            keep=[]
            for values in groups.values():
                if len(values)<3:
                    status['too few']+=1
                elif None in values:
                    status['invalid heading']+=1
                else:
                    result=reduce_site(values,origin)
                    if result is None:
                        status['duplicate']+=1
                    else:
                        keep.append(result)
            print('origin',origin,sorted(status.items()),'kept',len(keep))
            for i,g in enumerate(sorted(keep)):
                out.writerow([origin,i,*[' '.join(map(str,col)) for col in zip(*g)]])


if __name__=='__main__':
    main(Path(sys.argv[1]))
