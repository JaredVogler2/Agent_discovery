"""City of Chicago published aggregates only. No inventory or rider details requested."""
import csv,hashlib,io,subprocess
from collections import defaultdict
from datetime import date,timedelta
from decimal import Decimal as D
from pathlib import Path
from urllib.parse import urlencode

START=date(2018,6,1)
CACHE=Path('scratch')
CACHE.mkdir(exist_ok=True)
log=[]
def query(table,select,clock,groups,left,right):
    s,t=[(START+timedelta(days=i)).isoformat() for i in [left,right]]
    where=f"{clock} >= '{s}T00:00:00' and {clock} < '{t}T00:00:00'"
    args={'$select':select,'$where':where,'$group':groups,'$order':groups,'$limit':50000}
    url=f'https://data.cityofchicago.org/resource/{table}.csv?'+urlencode(args)
    cache=CACHE/(hashlib.sha256(url.encode()).hexdigest()+'.csv')
    if not cache.exists():
        print('Fetching',table,clock,s,t,flush=True)
        response=subprocess.check_output(['curl','-fsSL','--retry','2','--max-time','100',url])
        cache.write_bytes(response)
    raw=cache.read_bytes()
    rows=list(csv.reader(io.StringIO(raw.decode('utf-8-sig'))))
    assert 1<len(rows)<50001,rows[:1]
    log.append([url,len(rows)-1,hashlib.sha256(raw).hexdigest()])
    return rows[1:]

def save(name,head,data):
    with open(name+'.csv','w') as f:csv.writer(f,lineterminator='\n').writerows([head]+list(data))

def station(value):
    try:
        d=D(value)
        if d==int(d):return int(d)
    except (ValueError,ArithmeticError):pass
    return -1

def capacities():
    fields=['id','count(*)','count(distinct date_trunc_ymd(timestamp))']
    for name in ['total_docks','latitude','longitude']:
        fields.extend([f'{fn}({name})' for fn in ['count','min','max']])
    rows=query('eq45-8inv',','.join(fields),'timestamp','id',0,30)
    kept={}
    data=[]
    for row in rows:
        i,n,days,nd,low,high,nx,x1,x2,ny,y1,y2=row
        k=station(i)
        ok=(k>=0 and days=='30' and n==nd==nx==ny and D(low)>0 and D(low)==D(high)
            and D(x2)-D(x1)<=D('.001') and D(y2)-D(y1)<=D('.001'))
        if ok:
            assert k not in kept
            kept[k]=int(low)
        data.append([k,n,days,nd,low,high,nx,str(D(x2)-D(x1)) if x1 else '',
                     ny,str(D(y2)-D(y1)) if y1 else '',int(ok)])
    save('stations','id n days dock_n min max lat_n lat_span lon_n lon_span kept'.split(),data)
    return kept

def endpoints(kept):
    series=defaultdict(lambda:[0,0])
    city=[[0]*4 for _ in range(720)]
    for direction,(clock,key) in enumerate([('start_time','from_station_id'),('stop_time','to_station_id')]):
        groups=f'{key},date_trunc_ymd({clock}),date_extract_hh({clock})'
        for a in range(0,30,3):
            rows=query('fg6s-gzvg',groups+',count(*)',clock,groups,a,a+3)
            for i,day,h,n in rows:
                k=station(i)
                t=(date.fromisoformat(day[:10])-START).days*24+int(h)
                assert 24*a<=t<24*(a+3)
                city[t][direction]+=int(n)
                if k in kept:
                    series[k,t][direction]+=int(n)
                    city[t][direction+2]+=int(n)
    save('city','hour starts returns kept_starts kept_returns'.split(),[[t,*r] for t,r in enumerate(city)])
    save('net',['id','capacity']+list(range(720)),([i,c]+[series[i,t][1]-series[i,t][0] for t in range(720)] for i,c in sorted(kept.items())))
    save('queries',['url','rows','sha256'],log)
    assert len(kept)>=100 and all(sum(r[k] for r in city[t:t+24]) for k in (0,1) for t in range(0,720,24))

if __name__=='__main__':endpoints(capacities())
