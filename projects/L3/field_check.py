"""Lead check of aggregate heat runs using arrays and moving sums."""
from datetime import date,timedelta
from collections import defaultdict,Counter
from fractions import Fraction
import csv,gzip
import numpy as np

values=defaultdict(dict)
with gzip.open('raw.csv.gz','rt') as data:
    rows=csv.reader(data)
    next(rows)
    for site,day,*cells in rows:
        d=date.fromisoformat(day)
        assert d not in values[site] and len(cells)==6
        values[site][d]=[int(v) for v in cells]

def span(y,z):
    a=date(y,1,1)
    return [a+timedelta(i) for i in range((date(z,1,1)-a).days)]

base=[d for d in span(1982,2012) if (d.month,d.day)!=(2,29)]
test=span(2012,2023)
lookup={(d.month,d.day):i for i,d in enumerate(span(2001,2002))}

def margins(x,y):
    def extend(v):
        return np.column_stack([v,v.sum(1)])
    v=extend(x).reshape(30,365,-1)
    samples=np.concatenate([np.roll(v,j,axis=1) for j in range(-5,6)])
    ranked=np.partition(samples,[296,297],axis=0)
    # Zero-based position 296.1, denominators 10 then 31 then 2 for leap day.
    quantile=9*ranked[296]+ranked[297]
    smooth=sum(np.roll(quantile,j,axis=0) for j in range(-15,16))
    threshold=np.array([2*smooth[lookup[d.month,d.day]] if (d.month,d.day) in lookup
                        else smooth[58]+smooth[59] for d in test])
    return 620*extend(y)-threshold

def local_runs(x):
    k=np.ones(5,dtype=int)
    hits=np.convolve(x,k,'valid')==5
    return np.convolve(hits,k,'full')>0

def intervals(x):
    ends=np.flatnonzero(np.diff(np.r_[False,x,False])).reshape(-1,2)
    for i,j in ends:
        if i>=4 and j<=len(test)-4 and j-i>=5:
            yield i,j

def compatible(x):
    days,n=x.shape
    cuts={Fraction(j,k) for k in range(1,n) for j in range(-8*k,8*k+1)}
    order=sorted(cuts)
    probes=sorted(cuts|{(a+b)/2 for a,b in zip(order,order[1:])})
    valid=[]
    for h in probes:
        t=np.arange(days)[:,None]*h.denominator-h.numerator*np.arange(n)
        u,v=t[x].min(),t[x].max()
        cool=t[~x]
        if v-u>=4*h.denominator or ((cool>=u)&(cool<=v)).any():continue
        if (cool<u).any() and (cool>v).any() and cool[cool>v].min()-cool[cool<u].max()<=h.denominator:continue
        valid.append(h)
    return bool(valid),any(h.denominator==1 for h in valid)

assert set(values)=={'Atl','Cal','Jpn','Aus'}
details=[]
for site,s in sorted(values.items()):
    assert len(s)==len(span(1982,2023))
    for first,last in [(0,6),(0,3),(3,6)]:
        n=last-first
        raw=margins(*[np.array([s[d][first:last] for d in window],dtype=np.int64) for window in (base,test)])
        for pad in [0,6200]:
            cell=raw[:,:n]-pad
            blocked=np.column_stack([local_runs(x>0) for x in cell.T])
            stressed=np.column_stack([local_runs(x>-6200) for x in raw[:,:n].T])
            aggregate=raw[:,n]-pad*n
            local_mean=cell.sum(1)
            for method,detector in [('aggregate',aggregate),('mean_threshold',local_mean)]:
                counts=Counter()
                for i,j in intervals(detector>0):
                    counts['total']+=1
                    if blocked[i:j].any():continue
                    counts['isolated']+=1
                    if local_mean[i:j].min()<=0:continue
                    counts['supported']+=1
                    if (first,last,pad,method)!=(0,6,0,'aggregate'):continue
                    x=cell[i:j]>0
                    onsets=[np.flatnonzero(t) for t in x.T if t.any()]
                    start=[t[0] for t in onsets]
                    ordered=(len(set(start))>=3 and (start==sorted(start) or start==sorted(start,reverse=True))
                             and all(t[-1]-t[0]+1==len(t) for t in onsets))
                    robust=not stressed[i:j].any() and min(aggregate[i:j].min(),local_mean[i:j].min())>6200*n
                    fit=compatible(x) if len(onsets)>=3 else ('na','na')
                    details.append((site,test[i],test[j-1],j-i,len(onsets),ordered,robust,*fit))
                print(site,first,last,pad,method,counts['total'],counts['isolated'],counts['supported'])
print('site start end length active ordered robust real integer')
for row in details:print(*row)
