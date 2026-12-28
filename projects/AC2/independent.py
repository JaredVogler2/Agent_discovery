"""Explicit common lower readings, gain-scaled overshoots and two trigger histories."""
import csv
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog

@lru_cache(None)
def bound(events,mode):
    n=len(events)
    # Separate product P for each trigger sign. Equate them in the common-width model.
    v=2*(3+2*n)+n+1
    E=np.eye(v)
    L=E[-1-n:-1]
    inequalities=[]
    equations=[]
    box=[(None,None)]*v
    box[-1]=(0,None)
    for b in (0,1):
        j=b*(3+2*n)
        A,P,Q=E[j:j+3]
        box[j]=(.8,1.2)
        if mode!='split':equations.append(P-Q)
        for p in (P,Q):
            if mode=='width':equations.append(p-4*A)
            inequalities.extend([3*A-p,p-5*A])
        for i,(s,D) in enumerate(events):
            p=P if s>0 else Q
            y,q=E[j+3+2*i:j+5+2*i]
            box[j+4+2*i]=(.5,.5) if mode=='q' else (.25,.75)
            if mode!='drift' and i:equations.append(q-E[j+4])
            inequalities.extend([-y,y-(.5 if mode=='double' else .25)*A])
            err=L[i]+D*q-s*(p+y)+b*A
            inequalities.extend([err-E[-1],-err-E[-1]])
    opt=linprog(E[-1],A_ub=inequalities,b_ub=np.zeros(len(inequalities)),
                A_eq=equations or None,b_eq=np.zeros(len(equations)) if equations else None,
                bounds=box,method='highs-ipm')
    assert opt.success
    return max(0.,opt.fun)

from collections import defaultdict
modes=['main','q','width','drift','split','double','common']
table=defaultdict(list)
with open('independent.csv','w') as f:
    wr=csv.writer(f,lineterminator='\n')
    wr.writerow(['id']+modes)
    for r in csv.DictReader(open('inputs.csv')):
        sequence=list(zip(*[map(int,r[col].split()) for col in ['signs','contrasts']]))
        key=tuple(sorted(set(sequence)))
        values=[bound(key,m) for m in modes[:-1]]
        values.append(max(0,values[0]-.15))
        wr.writerow([r['id']]+[round(x,10) for x in values])
        table[len(sequence)].append(values)
print(*modes)
for n,t in table.items():
    print(n,len(t),'discriminated',*np.sum(np.array(t)>.20000001,axis=0))
    print(n,'maxima',*np.round(np.max(t,axis=0),9))

