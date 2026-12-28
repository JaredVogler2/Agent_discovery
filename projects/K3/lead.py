"""Unperturbed held-out subspace score by direct covariance products."""
from itertools import combinations
import csv,gzip
from collections import Counter
import numpy as np

sites='BOU BSL FRD FRN NEW TUC'.split()
import sys
phase = sys.argv[1] if len(sys.argv)>1 else 'test'
days='2023-03-24 2023-04-24 2024-05-11 2024-10-11'.split()
prefix=''
if phase=='dev':
    days='2015-03-17 2017-09-08 2018-08-26 2021-11-04'.split()
    prefix='dev_'
raw=np.full((4,6,1440,3),np.nan)
with gzip.open(prefix+'raw.csv.gz','rt') as f:
    for r in csv.DictReader(f):
        if r['day'] in days and all(r[k] for k in 'XYZ'):
            raw[days.index(r['day']),sites.index(r['site']),int(r['minute'])]=[float(r[k]) for k in 'XYZ']
edges=list(combinations(range(6),2))
H=np.array([np.eye(6)[j]-np.eye(6)[i] for i,j in edges])
codes=np.array([np.zeros(6,dtype=int)]+[k*e for e in np.eye(6,dtype=int) for k in (-2,-1,1,2)])
with open(prefix+'sources.csv') as f:
    coords={r['site']:[(float(r['lon'])+180)%360-180,float(r['lat'])] for r in csv.DictReader(f)}
G=H@np.array([coords[s] for s in sites])
def score(a,b):
    cross=a.T@b
    return round(float(np.trace(np.linalg.solve(a.T@a,cross)@np.linalg.solve(b.T@b,cross.T))/3),10)

from functools import lru_cache
counts=[Counter(),Counter()]
for day,a in zip(days,raw):
    for h in range(4):
        block=a[:,h*360:(h+1)*360]
        if not np.all(np.abs(block)<90000):continue
        x=np.diff(block,axis=1)
        if np.min(np.linalg.matrix_rank(x-x.mean(1,keepdims=True)))<3:continue
        def sample(i,d):
            y=x[i,11+d:347+d]
            return y-y.mean(0)
        @lru_cache(None)
        def lag(i,j,u,v):
            return max(range(-5,6),key=lambda k:(score(sample(i,-u),sample(j,k-v)),-abs(k),-k))
        for label,c in enumerate(codes):
            y=np.array([lag(i,j,c[i],c[j]) for i,j in edges])
            for plane,stats in enumerate(counts):
                def residual(v):
                    return v-G@np.linalg.lstsq(G,v,rcond=None)[0] if plane else v
                alphabet=residual(H@codes.T).T
                dist=np.linalg.norm(alphabet-residual(y),axis=1)
                pick=np.argmin(np.round(dist**2,10))
                radius=min(np.linalg.norm(i-j) for i,j in combinations(alphabet,2))/2
                stats['total']+=1
                if label:
                    stats['injected']+=1
                    stats['recovered']+=int(pick==label)
                else:
                    stats['false']+=int(pick!=0)
                if dist[pick]<radius:
                    stats['qualified']+=1
                    stats['correct']+=int(pick==label)
for k,stats in zip(('raw','plane'),counts):
    print(k,sorted(stats.items()))
