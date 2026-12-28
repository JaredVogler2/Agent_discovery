"""Compare Australian historical CoastWatch values to PSL daily extraction."""
import csv,sys,hashlib
from pathlib import Path
from datetime import date
from decimal import Decimal
from urllib.request import urlopen
historical=Path(sys.argv[1])
cache=Path(sys.argv[2])
cache.mkdir(parents=True,exist_ok=True)
with historical.open() as f:
    ref={(r['date'],i):int(r[f'c{i}']) for r in csv.DictReader(f) if r['site']=='Aus' for i in range(6)}
seen=set()
base='https://coastwatch.pfeg.noaa.gov/erddap/griddap/ncdcOisst21Agg_LonPM180.csv?sst'
out=csv.writer(sys.stdout,lineterminator='\n')
out.writerow(['start','end','url','sha256','values','mismatches'])
for y in [1991,1993,1995,1997]:
    p=cache/f'Aus-{y}-{y+1}.csv'
    query=f'[({y}-01-01):1:({y+1}-12-31)][0][(-33.875)][(152.625):1:(153.875)]'
    url=base+query.replace('[','%5B').replace(']','%5D')
    if not p.exists():
        with urlopen(url,timeout=180) as f:p.write_bytes(f.read())
    n=bad=0
    with p.open() as f:
        rows=csv.reader(f)
        next(rows);next(rows)
        for stamp,z,lat,lon,v in rows:
            d=date.fromisoformat(stamp[:10])
            if d.year==1991:continue
            assert (y<=d.year<=y+1 or d==date(y-1,12,31)) and stamp.endswith('T12:00:00Z') and float(z)==0
            j=(float(lon)-152.625)*4
            assert float(lat)==-33.875 and j==int(j) and 0<=j<=5
            key=str(d),int(j)
            if d.year<y:
                assert key in seen and Decimal(v)*100==ref[key]
                continue
            assert key not in seen
            seen.add(key)
            n+=1
            bad+=Decimal(v)*100!=ref[key]
    out.writerow([y,y+1,url,hashlib.sha256(p.read_bytes()).hexdigest(),n,bad])
    assert bad==0
assert len(seen)==len(ref)-1177*6
