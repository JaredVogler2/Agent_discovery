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
for cool,hot,tau,p in [(1200,3000,1,1.8),(1200,3000,2,2.2),(1600,2400,1,1.8)]:
    F={e:log(exp((11000-e)/cool)+exp((11000-e)/hot)) for e in data}
    flux={key:a*exp(F[e]-tau*(w/2.2)**(-p)) for e in data for w,a,key in data[e]}
    ref=max(flux.values())
    for limit,floor in product([2.8,4.8],[.001,.01,.05]):
        count=0
        best=[]
        for l,m,h in combinations(sorted(data),3):
            pairs=[list(combinations(sorted(r for r in data[e] if 1.5<=r[0]<=limit and flux[r[2]]>=ref*floor),2)) for e in (l,m,h)]
            for a,b,c in product(*pairs):
                lines=sorted(a+b+c)
                if any(2000*(y[0]-x[0])<x[0]+y[0] for x,y in zip(lines,lines[1:])):continue
                count+=1
                if crossed(b,a) and crossed(b,c):
                    d=(F[l]+(F[h]-F[l])*(m-l)/(h-l)-F[m])/2
                    best.append((-d,-min(flux[k]/ref for w,v,k in lines),sorted(k for w,v,k in lines)))

        print(cool,hot,tau,limit,floor,count,len(best),round(-min(best)[0],8) if best else None)
        if best and limit==2.8 and floor==.01: print(min(best)[2])
