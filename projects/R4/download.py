"""Retrieve public historical USACE hourly elevations only."""
from datetime import datetime,timezone
from urllib.request import Request,urlopen
from urllib.parse import urlencode
import hashlib,json,csv,gzip,io,time
from concurrent.futures import ThreadPoolExecutor

def query(task):
    year,kind=task
    name='BON.Elev-'+kind+'.Inst.1Hour.0.CBT-REV'
    params=dict(office='NWDP',name=name,begin=f'{year}-01-01T00:00:00Z',end=f'{year+1}-01-01T00:00:00Z',
                unit='SI',**{'page-size':12000})
    url='https://cwms-data.usace.army.mil/cwms-data/timeseries?'+urlencode(params)
    req=Request(url,headers={'Accept':'application/json;version=2'})
    for attempt in range(3):
        try:
            data=urlopen(req,timeout=90).read()
            break
        except OSError:
            if attempt==2:raise
            time.sleep(2)
    d=json.loads(data)
    assert d['name']==name and d['units']=='m' and d['office-id']=='NWDP'
    rows=d['values']
    assert not d.get('next-page') and len(rows)>=8000,(len(rows),d.keys())
    return [url,hashlib.sha256(data).hexdigest(),len(rows),d['units'],d['time-zone'],d['value-columns']],[(kind,t,v,q) for t,v,q in rows]

if __name__=='__main__':
    tasks=[(y,k) for y in range(2023,2026) for k in ('Forebay','Tailwater')]
    with ThreadPoolExecutor(2) as pool,open('archive.csv','w') as a,gzip.GzipFile('hourly.csv.gz','wb',mtime=0) as h,io.TextIOWrapper(h) as out:
        meta=csv.writer(a,lineterminator='\n')
        w=csv.writer(out,lineterminator='\n')
        meta.writerow('url sha256 rows units zone columns'.split())
        w.writerow('series unix_ms value_m quality'.split())
        for metadata,rows in pool.map(query,tasks):
            meta.writerow(metadata)
            w.writerows(rows)
            print(metadata[0],metadata[2],flush=True)
