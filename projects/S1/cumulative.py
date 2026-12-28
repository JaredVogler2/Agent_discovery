"""Eliminate offset splits by their cumulative attainable bands."""
from itertools import combinations
from scipy.optimize import linprog
import csv,sys
from datetime import date
import numpy as np
from collections import defaultdict
panel=defaultdict(list)
with open(sys.argv[1]+'.csv') as f:
    for row in csv.DictReader(f):
        if row['current']:
            t=date.fromisoformat(row['sunday'])
            assert t.weekday()==6
            panel[t.year].append((t.toordinal()//7,row['stage'],int(row['current'])))
def check(years,e,restricted):
    n=6
    ticks={}
    for y in years:
        ts=[t for t,stage,p in panel[y]]
        for t in range(min(ts)-7,max(ts)+2):
            ticks[y,t]=n
            n+=6
    ub=[]
    rhs=[]
    eq=[]
    m=np.eye(n)[:6]
    for (y,t),j in ticks.items():
        z=np.eye(n)[j:j+6]
        if (y,t-1) in ticks:
            ub.extend(np.eye(n)[j-6:j]-z)
            rhs.extend([0]*6)
        if (y,t+1) not in ticks:eq.extend(z-m)
    for y in years:
        for t,stage,p in panel[y]:
            j=ticks[y,t]
            if stage=='P':
                z=np.eye(n)[j:j+6]
                ub.extend([z.sum(0),-z.sum(0)])
                rhs.extend([p+e,e-p])
                if restricted:
                    ub.extend(100*z-(p+e)*m)
                    ub.extend((p-e)*m-100*z)
                    rhs.extend([0]*12)
            else:
                # Each lag bin can emerge either immediately after q weeks
                # or one week later. Only the newest cohort remains free.
                idx=[ticks[y,t-q]+q for q in range(6)]
                early=np.zeros(n)
                late=np.zeros(n)
                early[idx]=1
                late[[a-6 for a in idx]]=1
                ub.extend([late,-early])
                rhs.extend([p+e,e-p])
    sol=linprog(np.zeros(n),ub,rhs,[m.sum(0)]+eq,[100]+[0]*len(eq))
    assert sol.status in (0,2)
    if sol.success:
        assert max(np.dot(ub,sol.x)-rhs)<1e-6
    return int(sol.success)
for count in (1,2):
    for years in combinations(sorted(panel),count):
        print(*years,check(years,.5,False),check(years,2,True))

