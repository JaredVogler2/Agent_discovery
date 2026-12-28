"""Independent enumeration by crossing intervals on the wavelength axis."""
from itertools import combinations,product
from collections import defaultdict
from math import exp,log
import csv
data=defaultdict(list)
for row in list(csv.reader(open('lines.csv')))[1:]:
    w,e,g,a=map(float,row[4:])
    data[e].append((w,g*a/w,tuple(map(int,row[:4]))))
def crossed(x,y):
    return sum(x[0][0]<v[0]<x[1][0] for v in y)==1
from itertools import groupby
def runs(lines):
    return min(len(list(groupby(z for _,z in lines if z in (1,j)))) for j in (0,2))
F={e:log(exp((11000-e)/1200)+exp((11000-e)/3000)) for e in data}
flux={key:a*exp(F[e]-tau*(w/2.2)**(-1.8)) for tau in [1] for e in data for w,a,key in data[e]}
ref=max(flux.values())
for floor in [.01,.001]:
    best=[[],[],[]]
    for l,m,h in combinations(sorted(data),3):
        d=(F[l]+(F[h]-F[l])*(m-l)/(h-l)-F[m])/2
        if d<=.1:continue
        pools=[]
        for j,e in enumerate([l,m,h]):
            pool=[(w,j) for w,_,k in data[e] if flux[k]>=ref*floor]
            pools.append([x for n in (2,3) for x in combinations(pool,n)])
        for a,b,c in product(*pools):
            lines=sorted(a+b+c)
            if any(2000*(y[0]-x[0])<x[0]+y[0] for x,y in zip(lines,lines[1:])):continue
            n=runs(lines)
            if n<4:continue
            best[0].append(lines[-1][0])
            if n>=5:best[1].append(lines[-1][0])
            if all(runs(lines[:i]+lines[i+1:])>=4 for i in range(len(lines))):best[2].append(lines[-1][0])
    print(floor,[(len(s),min(s,default=None)) for s in best])
