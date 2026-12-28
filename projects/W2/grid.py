"""Check rounded inner endpoints by constructing discrete probability measures."""
import csv
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog
cases=defaultdict(list)
for r in csv.DictReader(open('inputs.csv')):
    if r['mode']=='normal':cases[r['case']].append(r)

def check(a,b,row,bits):
    t=int(row['T'])
    x,y=np.exp(-3600/(b+4*a*(t+np.array([-80,80]))))
    left=np.array([int(row[f'left{bits}_{i}']) for i in range(1,4)])/2**bits
    z=np.linspace(x,y,33)
    for depth in range(20):
        M=z[None,:]**np.arange(1,4)[:,None]
        A=np.column_stack([np.vstack([M,-M]),-np.ones(6)])
        res=linprog(np.r_[np.zeros(len(z)),1],A_ub=A,b_ub=np.r_[left+2.**(-bits),-left],
            A_eq=[np.r_[np.ones(len(z)),0]],b_eq=[1],bounds=[(0,None)]*len(z)+[(None,None)],
            options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
        assert res.success,res.message
        p=np.maximum(res.x[:-1],0)
        m=M@(p/p.sum())
        if max(np.max(left-m),np.max(m-left-2.**(-bits)))<=1e-10:return depth
        j=np.flatnonzero(p>0)
        k=np.unique(np.clip(np.r_[j-1,j],0,len(z)-2))
        z=np.sort(np.r_[z,(z[k]+z[k+1])/2])
    raise ValueError((a,b,row['case'],bits,t))
depths=[]
for item in csv.DictReader(open('balanced.csv')):
    for side in ('min','max'):
        a,b=[float(item[side+s]) for s in ('_inner','_B')]
        assert a>=0 and b>=0
        for row in cases[item['case']]:
            depths.append(check(a,b,row,int(item['bits'])))
print(len(depths),'gate witnesses within 1e-10, maximum refinement depth',max(depths))
