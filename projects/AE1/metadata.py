"""Acquire only public NOS station thresholds and datums."""
import csv,sys,json,time
from hashlib import sha256
from decimal import Decimal
from urllib.request import urlopen
from pathlib import Path
names={'9410170':'San Diego','9410230':'La Jolla','9410660':'Los Angeles','9410840':'Santa Monica','9411340':'Santa Barbara','9412110':'Port San Luis','9413450':'Monterey','9414290':'San Francisco'}
def read(s,v):
    url=f'https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{s}/{v}.json?units=metric'
    for dt in (.6,4,10):
        time.sleep(dt)
        try:
            payload=urlopen(url,timeout=30).read()
            return json.loads(payload,parse_float=Decimal),url,sha256(payload).hexdigest()
        except OSError as exc:print(s,v,exc,flush=True)
    raise RuntimeError((s,v))
if __name__=='__main__':
    with Path(sys.argv[1]).open('w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('station,name,threshold,MHHW,GT,epoch,flood_url,flood_sha256,datum_url,datum_sha256'.split(','))
        for s,name in names.items():
            r,u,h=read(s,'floodlevels')
            d,v,k=read(s,'datums')
            assert d['units']=='meters'
            a={p['name']:p['value'] for p in d['datums']}
            assert a['STND']==0
            if r["nos_minor"] is None:
                print(s,name,"missing",flush=True)
                w.writerow([s,name,"",int(a["MHHW"]*1000),int(a["GT"]*1000),d["epoch"],u,h,v,k])
                continue
            values=[1000*x for x in (r['nos_minor'],a['MHHW'],a['GT'])]
            assert all(x==int(x) for x in values)
            print(s,name,*values,d['epoch'],flush=True)
            w.writerow([s,name,*map(int,values),d['epoch'],u,h,v,k])
