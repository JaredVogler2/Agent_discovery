"""Exact SST run classification. Standard library, Python >=3.10."""
import csv,gzip
from datetime import date,timedelta
from collections import defaultdict
from itertools import groupby,product

SCALE=620 # units per hundredth degree, accounting for 0.1 quantile, smoothing and leap days

def calendar(d):
    return (date(2001,d.month,d.day)-date(2001,1,1)).days if (d.month,d.day)!=(2,29) else None


def thresholds(series,base,days):
    bins=[[] for _ in range(365)]
    for i,z in zip(base,series,strict=False):
        if i is not None:bins[i].append(z)
    assert all(len(x)==30 for x in bins)
    def quantile(t):
        a=sorted(x for j in range(t-5,t+6) for x in bins[j%365])
        # linear interpolation at zero-based rank 329*0.90 = 296.1
        return a[296]*9+a[297]
    q=list(map(quantile,range(365)))
    sm=[sum(q[j%365] for j in range(t-15,t+16)) for t in range(365)]
    return [2*sm[i] if i is not None else sm[58]+sm[59] for i in days]


def runs(flags):
    start=0
    for flag,group in groupby(flags):
        n=sum(1 for _ in group)
        if flag and n>=5:yield start,start+n
        start+=n


def pattern(masks,n):
    starts=[]
    for i in range(n):
        times=[t for t,m in enumerate(masks) if (m>>i)&1]
        if not times:continue
        if len(times)!=1+times[-1]-times[0]:return False,False,''
        starts.append(times[0])
    order=len(set(starts))>=3 and (starts==sorted(starts) or starts==sorted(starts,reverse=True))
    if n==6 and len(starts)>=3:
        for h,w,d in product(range(1,9),range(1,5),[-1,1]):
            # at least one active cell on the first day
            for offset in range(1-w-5*h,1):
                if all(m==sum(1<<i for i in range(6) if 0<=t-(offset+(i if d>0 else 5-i)*h)<w)
                       for t,m in enumerate(masks)):
                    return True,order,f'{h*d}:{w}:{offset}'
    return True,order,''


def measure(dates,temps,thresholds_sum,cell_gaps,cut,detector):
    n=len(cell_gaps)
    margins=[x*SCALE-y for x,y in zip(temps,thresholds_sum)]
    pooled=list(map(sum,zip(*cell_gaps)))
    values=margins if detector=='mean' else pooled
    series=[{t for i,j in runs(v>cut for v in row) for t in range(i,j)} for row in cell_gaps]
    loose=[{t for i,j in runs(v>-10*SCALE for v in row) for t in range(i,j)} for row in cell_gaps]
    for i,j in runs(v>cut*n for v in values):
        edge=i<4 or j>len(values)-4
        overlap=sum(not s.isdisjoint(range(i,j)) for s in series)
        a,b=min(margins[i:j]),min(pooled[i:j])
        isolated=overlap==0
        supported=isolated and b>cut*n
        masks=[sum(1<<k for k,row in enumerate(cell_gaps) if row[t]>cut) for t in range(i,j)]
        one,order,match=pattern(masks,n) if supported else (False,False,'')
        conservative=min(a,b)>n*10*SCALE and all(s.isdisjoint(range(i,j)) for s in loose)
        if supported:
            assert all(masks) and len(set(masks))>1
            assert not all(m&z==m for m,z in zip(masks,masks[1:]))
            assert not all(m&z==z for m,z in zip(masks,masks[1:]))
        yield [dates[i],dates[j-1],j-i,int(edge),overlap,int(isolated),int(supported),int(one),int(order),match,
               int(conservative),a,b,' '.join(map(str,masks))]


def load():
    raw=defaultdict(list)
    with gzip.open('raw.csv.gz','rt') as f:
        for site,day,*v in list(csv.reader(f))[1:]:
            assert len(v)==6
            raw[site].append((date.fromisoformat(day),v))
    assert set(raw)=={'Atl','Cal','Jpn','Aus'}
    for site,rows in raw.items():
        dates=[day for day,v in rows]
        assert dates[0]==date(1982,1,1) and dates[-1]==date(2022,12,31)
        assert all(b-a==timedelta(days=1) for a,b in zip(dates,dates[1:]))
        missing=sum(v.count('') for day,v in rows)
        print(site,len(rows),'missing',missing)
        if missing:continue
        yield site,dates,[[int(x) for x in v] for day,v in rows]


def write(name,header,data):
    with open(name,'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(data)


def main():
    tables=[]
    events=[]
    daily=[]
    for site,dates,vals in load():
        split=dates.index(date(2012,1,1))
        base=list(map(calendar,dates[:split]))
        days=list(map(calendar,dates[split:]))
        gaps=[[x*SCALE-y for x,y in zip(s[split:],thresholds(s,base,days))] for s in zip(*vals)]
        for panel,lo,hi in [('all',0,6),('west',0,3),('east',3,6)]:
            sums=[sum(r[lo:hi]) for r in vals]
            q=thresholds(sums,base,days)
            subset=gaps[lo:hi]
            for t,day in enumerate(dates[split:]):
                daily.append([site,panel,day,sums[split+t]*SCALE-q[t],sum(g[t] for g in subset),
                              ' '.join(str(g[t]) for g in subset)])
            for detector,cut in product(['mean','pooled'],[0,10]):
                key=[site,panel,detector,cut]
                runs_all=list(measure(dates[split:],sums[split:],q,subset,cut*SCALE,detector))
                events.extend([*key,*r] for r in runs_all)
                runs_ok=[r for r in runs_all if not r[3]]
                tables.append([*key,len(runs_all)-len(runs_ok),len(runs_ok),
                               *(sum(bool(r[i]) for r in runs_ok) for i in [5,6,7,8,9,10]),
                               *(max([r[2] for r in runs_ok if r[i]],default=0) for i in [5,6])])
    k='site panel detector cut_centi '
    write('events.csv',k+'start end days edge overlap isolated supported single ordered pulse conservative sum_gap pooled_gap masks',events)
    write('counts.csv',k+'excluded events isolated supported single ordered pulse conservative longest_isolated longest_supported',tables)
    write('daily.csv','site panel date sum_gap pooled_gap cell_gaps',daily)
    for r in tables:
        if r[1]=='all':print(*r)


if __name__=='__main__':
    main()
