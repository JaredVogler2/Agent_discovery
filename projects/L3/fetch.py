"""Download and canonicalize four OISST transects with a reusable local cache."""
from datetime import date,timedelta
from decimal import Decimal
from urllib.request import urlopen
from pathlib import Path
from hashlib import sha256
import csv,io,gzip,sys,time
from concurrent.futures import ThreadPoolExecutor

ROOT='https://coastwatch.pfeg.noaa.gov/erddap/griddap/ncdcOisst21Agg_LonPM180.csv?sst'
NATIVE={('Aus',2004,2004)} # alternate 0..360 CoastWatch mirror
SITES={'Atl':(39.125,-71.875),'Cal':(36.125,-124.875),'Jpn':(34.125,141.125),'Aus':(-33.875,152.625)}
CACHE=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/oisst-L3')
END=Path(sys.argv[2]) if len(sys.argv)>2 else Path('/tmp/l3ncei')
PSL=Path(sys.argv[3]) if len(sys.argv)>3 else Path('/tmp/l3psl')
LATEST='https://www.ncei.noaa.gov/erddap/griddap/ncdc_oisst_v2_avhrr_by_time_zlev_lat_lon.csv?sst'
for path in CACHE,END:path.mkdir(parents=True,exist_ok=True)


def batch(site,lo,hi):
    lat,lon=SITES[site]
    latest=lo>=2021
    if latest or (site,lo,hi) in NATIVE:lon=lon%360
    query=f'[({lo}-01-01):1:({hi}-12-31)][0][({lat})][({lon}):1:({lon+1.25})]'
    url=(LATEST if latest else ROOT)+query.replace('[','%5B').replace(']','%5D')
    if (site,lo,hi) in NATIVE:url=url.replace('_LonPM180','')
    path=(END if latest else CACHE)/f'{site}-{lo}-{hi}.csv'
    if not Path('sources.csv').exists() and not path.exists() and hi>lo and (CACHE/f'{site}-{lo}-{(lo+hi)//2}.csv').exists():
        mid=(lo+hi)//2
        yield from batch(site,lo,mid)
        yield from batch(site,mid+1,hi)
        return
    if not path.exists():
        for trial in range(3):
            try:
                print('request',site,lo,hi,flush=True)
                with urlopen(url,timeout=150) as f:
                    data=f.read()
                assert data.startswith(b'time,')
                path.write_bytes(data)
                break
            except OSError as err:
                print(err,flush=True)
                if hi>lo and not latest and not Path('sources.csv').exists():
                    mid=(lo+hi)//2
                    yield from batch(site,lo,mid)
                    yield from batch(site,mid+1,hi)
                    return
                if trial==2:raise
                time.sleep(2)
    data=path.read_bytes()
    rows=csv.reader(io.StringIO(data.decode()))
    assert next(rows)==['time','depth' if latest else 'zlev','latitude','longitude','sst']
    assert next(rows)[-1]==('Celsius' if latest else 'degree_C')
    day=date(lo,1,1)
    out=[]
    while day.year<=hi:
        line=[site,str(day)]
        for i in range(6):
            stamp,z,y,x,t=next(rows)
            assert stamp==str(day)+'T12:00:00Z' and float(z)==0
            assert float(y)==lat and float(x)==lon+i*.25
            if t=='NaN':
                line.append('')
            else:
                v=Decimal(t)*100
                assert abs(v-round(v))<Decimal('0.001') and -500<=v<=4500,t
                line.append(str(round(v)))
        out.append(','.join(line)+'\n')
        day+=timedelta(1)
    assert next(rows,None) is None
    yield (site,lo,hi,url,sha256(data).hexdigest()),out


def main():
    lines=['site,date,'+','.join('c'+str(i) for i in range(6))+'\n']
    checks=[]
    def get(args):
        return list(batch(*args))
    chunks=[]
    # Use a complete manifest for exact repeat downloads. Otherwise reuse
    # successful partial runs, preferring the widest available cached slice.
    if Path('sources.csv').exists():
        chunks=[(r['site'],int(r['first']),int(r['last'])) for r in csv.DictReader(open('sources.csv'))]
    else:
        for site in ['Aus','Atl','Jpn','Cal']:
            y=1982
            while y<=2020:
                if y==1992:y=1999
                limit=1991 if y<1992 else 2020
                done=[int(p.stem.split('-')[-1]) for p in CACHE.glob(f'{site}-{y}-*.csv') if int(p.stem.split('-')[-1])<=limit]
                hi=max(done) if done else min(limit,y+1)
                chunks.append((site,y,hi))
                y=hi+1
            chunks.append((site,2021,2022))
    with ThreadPoolExecutor(max_workers=2) as pool:
        for result in pool.map(get,chunks):
            for row,data in result:
                checks.append(row)
                lines.extend(data)
    extra=(PSL/'historical.csv').read_text().splitlines(keepends=True)
    assert extra[0]==lines[0]
    lines.extend(extra[1:])
    lines[1:]=sorted(lines[1:])
    pairs=[tuple(row.split(',')[:2]) for row in lines[1:]]
    first=date(1982,1,1)
    assert pairs==[(s,str(first+timedelta(i))) for s in sorted(SITES)
                   for i in range((date(2023,1,1)-first).days)]
    packed=''.join(lines).encode()
    if Path('sources.csv').exists():
        assert [list(map(str,r)) for r in checks]==list(csv.reader(open('sources.csv')))[1:]
    print('normalized CSV sha256',sha256(packed).hexdigest())
    path=Path('raw.csv.gz')
    if path.exists():
        assert gzip.decompress(path.read_bytes())==packed
    else:
        path.write_bytes(gzip.compress(packed,mtime=0))
    with open('sources.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['site','first','last','url','sha256'])
        w.writerows(checks)


if __name__=='__main__':
    main()
