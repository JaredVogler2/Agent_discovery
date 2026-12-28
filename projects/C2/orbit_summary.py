from collections import defaultdict
from fractions import Fraction as Q
groups=defaultdict(list)
data=defaultdict(list)
for row in open('orbit.txt'):
    *counts,L,a,b,v=map(int,row.split())
    k=len(counts)
    data[k].append((a,b,v))
    assert a<=b
    assert Q(1,sum(counts))<=Q(b,L*L)<=Q(1,max(counts))
    for up in [0,1]:
        rounded=tuple((119+n+up)//(2*n) for n in counts)
        for limit in ([12,20] if k<4 else [10]):
            if max(counts)<=limit:
                groups[k,limit,up,sum(counts),rounded].append((Q(30*b,L*L),counts))
for k,r in data.items():
    print(k,len(r),sum(x<y for x,y,v in r),sum(v for x,y,v in r))
for key in sorted({g[:3] for g in groups}):
    pairs=[(max(x)[0]-min(x)[0],min(x),max(x)) for g,x in groups.items() if g[:3]==key]
    print(key,len(pairs),sum(d>0 for d,*_ in pairs),sum(d>=Q(1,10) for d,*_ in pairs),max(pairs))

# Comparison added after the independent enumeration.
import csv
direct={}
for row in open('orbit.txt'):
    *ns,L,a,b,num=map(int,row.split())
    direct[tuple(ns)]=(L,a,b,num)
for row in csv.DictReader(open('phases.csv')):
    assert direct.pop(tuple(map(int,row['counts'].split())))==tuple(int(row[k]) for k in ('ticks','aligned','worst','states'))
assert not direct
