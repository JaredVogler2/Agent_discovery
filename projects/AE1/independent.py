"""Independent daily-grid audit of step limits."""
import pandas as pd
import numpy as np
import math

def panels(name):
    df=pd.read_csv(name+'.csv.gz',parse_dates=['utc_day'])
    for (s,y),g in df.groupby(['station',df.utc_day.dt.year]):
        dates=pd.date_range(f'{y}-01-01',f'{y}-12-31')
        assert (g.utc_day.values==dates.values).all()
        h=np.fromstring(' '.join(g.delta_mm).replace('?','nan'),sep=' ')
        assert h.size==240*len(dates)
        idx=np.flatnonzero(np.isfinite(h))
        limit=math.ceil(np.max(abs(np.diff(h[idx]))/np.diff(idx)))
        yield s,y,h,len(idx),limit

caps=pd.read_csv('calibration_caps.csv').set_index('station')
for s,y,h,n,r in panels('calibration'):
    cap=max(10,math.ceil(r/8)*10)
    assert (n,r,cap)==tuple(caps.loc[s,['valid','minimum_cap','cap']])
    print(s,n,r,cap)

from itertools import combinations

def counts(h,R,cut=0):
    # For observed points sorted by time, compatible cones from the nearest
    # observation on each side dominate all more distant cones on that side.
    t=np.arange(h.size)
    ok=t[np.isfinite(h)]
    if R is None:
        a,b=np.nan_to_num(h,nan=-np.inf),np.nan_to_num(h,nan=np.inf)
    else:
        j=ok.searchsorted(t)
        left=ok[np.maximum(j-1,0)]
        right=ok[np.minimum(j,len(ok)-1)]
        a=np.maximum(h[left]-R*abs(t-left),h[right]-R*abs(t-right))
        b=np.minimum(h[left]+R*abs(t-left),h[right]+R*abs(t-right))
        assert np.all(a<=b)
    return np.array([(v>=cut).reshape(-1,10).sum(0) for v in (a,b)])

def compare(a,b):
    low,high=a-b[::-1]
    out=[]
    for phase in range(10):
        p,q=low[phase],high[phase]
        u,v=low.sum()-p,high.sum()-q
        possible=(q>=1 and max(1,p)+u<0) or (p<=-1 and min(-1,q)+v>0)
        forced=(p>0 and q+v<0) or (q<0 and p+u>0)
        out.append((phase*6,int(possible),int(forced)))
    return out

table={}
for s,y,h,n,r in panels('test'):
    R=int(caps.loc[s,'cap'])
    valid=n>=.95*len(h) and r<=R and caps.loc[s,'coverage_ok']
    print(s,y,n,r,R,int(valid))
    if valid:
        for mode,k,cut in [('main',R,0),('double',2*R,0),('free',None,0),
                           ('strict',R,1),('lower',R,-50),('upper',R,50),
                           ('minimum',max(1,r),0)]:
            table.setdefault((y,mode),{})[s]=counts(h,k,cut)

rows=[]
for (y,mode),d in sorted(table.items()):
    for a,b in combinations(sorted(d),2):
        for m,p,f in compare(d[a],d[b]):
            rows.append([y,mode,a,b,m,p,f])
df=pd.DataFrame(rows,columns=['year','mode','a','b','minute','possible','forced'])
df.to_csv('independent.csv',index=False)
print(df.groupby(['year','mode'])[['possible','forced']].sum().to_string())

for s,y,h,n,r in panels('test'):
    if y!=2025: continue
    j=np.nanargmax(abs(np.diff(h)))
    time=pd.Timestamp('2025-01-01')+pd.Timedelta(minutes=6*int(j))
    print(s,time,int(h[j+1]-h[j]))
