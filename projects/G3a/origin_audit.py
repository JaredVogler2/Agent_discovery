"""Independent post hoc audit of both calendars via local subset enumeration."""
from itertools import combinations
from collections import defaultdict
from functools import cache
from fractions import Fraction
from bisect import bisect_right
import csv


@cache
def local(length, missing):
    # Between two observed wet days, enumerate each possible set of hidden wet days.
    costs=[]
    for count in range(len(missing)+1):
        vals=[]
        for opt in combinations(missing,count):
            cuts=(0,)+opt+(length,)
            vals.append(max(y-x-1 for x,y in zip(cuts,cuts[1:])))
        costs.append((min(vals),max(vals)))
    return costs


def annual(n,wet,mask):
    cuts=[-1]+[p for p in wet if p not in mask]+[n]
    quota=len(wet)+2-len(cuts)
    affected=defaultdict(list)
    for p in sorted(mask):
        j=bisect_right(cuts,p)
        affected[j].append(p-cuts[j-1])
    fixed=max((y-x-1 for j,(x,y) in enumerate(zip(cuts,cuts[1:]),1)
               if j not in affected),default=0)
    dp={0:(fixed,fixed)}
    for j,miss in affected.items():
        options=local(cuts[j]-cuts[j-1],tuple(miss))
        nxt={}
        for used,(lo,hi) in dp.items():
            for count,(a,b) in enumerate(options):
                k=used+count
                if k>quota:
                    break
                l,h=nxt.get(k,(n+1,0))
                nxt[k]=min(l,max(lo,a)),max(h,hi,b)
        dp=nxt
    return dp[quota]


data=defaultdict(dict)
with open('inputs/years.csv') as f:
    for r in csv.DictReader(f):
        s=r['categories']
        if s:
            data[r['station']][int(r['year'])]=(len(s),[i for i,v in enumerate(s) if v=='2'])
seen=set()
with open('phases.csv') as f:
    for row in csv.DictReader(f):
        station=row['station']
        step,start=int(row['stride']),int(row['origin'])
        key=station,step,start
        assert key not in seen
        seen.add(key)
        mask={(start+step*t)%365 for t in range(10)}
        years=data[station]
        bounds={year:annual(*info,mask) for year,info in years.items()}
        denom=sum((a-b)**2 for a,b in combinations(years,2))
        low=high=0
        for y,(p,q) in bounds.items():
            w=sum(y-z for z in years)
            low+=min(w*p,w*q)
            high+=max(w*p,w*q)
        assert Fraction(10*low,denom)==Fraction(row['low']),key
        assert Fraction(10*high,denom)==Fraction(row['high']),key
assert len(data)==6 and seen=={(s,d,p) for s in data for d in (1,36) for p in range(365)}
print(len(seen),'calendar comparisons independently verified')
