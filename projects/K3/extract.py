"""Retrieve direct USGS minute records. No INTERMAGNET redistribution."""
import csv,gzip,hashlib,io,sys,time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen
from itertools import product
from design import sites,dev,test

cache=Path(sys.argv[1])
cache.mkdir(exist_ok=True,parents=True)
def load(key):
    day,site=key
    name=cache/(day+'_'+site+'.min')
    route=name.with_suffix('.url')
    base=f'https://geomag.usgs.gov/ws/data/?id={site}&starttime={day}'
    hosts=['cwbpub','cwbpb','cwbp2','edgecwb']
    attempts=[base+f'&elements=X,Y,Z&data_host={h}.usgs.gov' for h in hosts]
    attempts.append(base)
    if Path('sources.csv').is_file():
        with open('sources.csv') as stream:
            attempts.insert(0,next(r['url'] for r in csv.DictReader(stream) if (r['day'],r['site'])==key))
    for retry,url in enumerate(attempts):
        if name.is_file(): url=route.read_text().strip() if route.is_file() else base
        try:
            data=name.read_bytes() if name.is_file() else urlopen(url,timeout=90).read()
            lines=data.decode('ascii').splitlines()
            meta=' '.join(' '.join(lines[:18]).split())
            assert f'IAGA CODE {site}' in meta and 'Reported XYZ' in meta and 'United States Geological Survey' in meta
            assert 'Data Type adjusted' in meta and 'Data Interval Type 1-minute' in meta
            lon,lat=(float(meta.split('Geodetic '+x+' ')[1].split()[0]) for x in ('Longitude','Latitude'))
            values=[['','',''] for _ in range(1440)]
            seen=set()
            for line in lines:
                if not line.startswith(day+' '): continue
                d,t,daynum,x,y,z,*rest=line.split()
                h,m,s=t.split(':')
                minute=int(h)*60+int(m)
                assert d==day and float(s)==0 and 0<=minute<1440 and minute not in seen
                seen.add(minute)
                values[minute]=[x,y,z]
            if not name.is_file():
                name.write_bytes(data)
                route.write_text(url)
            print(day,site,len(seen),flush=True)
            return [day,site,lon,lat,len(seen),hashlib.sha256(data).hexdigest(),url],values
        except Exception as error:
            print(day,site,retry,repr(error),flush=True)
            if retry==len(attempts)-1: raise
            time.sleep(12+2**retry)
if __name__=='__main__':
    phase=sys.argv[2] if len(sys.argv)>2 else 'all'
    days={'all':dev+test,'dev':dev,'test':test}[phase]
    with ThreadPoolExecutor(max_workers=1) as pool:
        result=list(pool.map(load,product(days,sites)))
    prefix='' if phase=='all' else phase+'_'
    with open(prefix+'sources.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['day','site','lon','lat','minutes','sha256','url'])
        w.writerows(x[0] for x in result)
    data=io.StringIO()
    w=csv.writer(data,lineterminator='\n')
    w.writerow(['day','site','minute','X','Y','Z'])
    for (day,site,*_),v in result:
        w.writerows([day,site,j,*row] for j,row in enumerate(v))
    Path(prefix+'raw.csv.gz').write_bytes(gzip.compress(data.getvalue().encode(),mtime=0))
