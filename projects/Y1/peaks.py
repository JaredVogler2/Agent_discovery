"""Numerical check by enumerating permitted orders and selecting a peak per type."""
from independent import possible,classify,raw
import numpy as np
import csv,json
from scipy.optimize import Bounds,LinearConstraint,milp

def peak_cost(R,order):
    X=np.array(R)[list(order)]
    N=X.sum(axis=1)
    n=X.shape[1]
    A=np.eye(11*n)
    y=A[:4*n].reshape(4,n,-1)
    diff=A[4*n:8*n]
    z=A[8*n:].reshape(3,n,-1)
    M=np.repeat(N,n)
    caps=np.r_[M,M,np.ones(3*n)]
    con=[LinearConstraint(y.sum(axis=1),N,N),
         LinearConstraint(A[:4*n]-diff,ub=X.ravel()),
         LinearConstraint((z[1:]-z[:-1]).reshape(2*n,-1),ub=0)]
    for j in range(3):
        # -1+z <= next proportion - current proportion <= z.
        limit=N[j]*N[j+1]
        con.append(LinearConstraint(N[j]*y[j+1]-N[j+1]*y[j]-limit*z[j],-limit,0))
    fit=milp(diff.sum(axis=0),integrality=1,bounds=Bounds(0,caps),constraints=con,
             options={'mip_rel_gap':0.0})
    assert fit.success and abs(fit.fun-round(fit.fun))<1e-6
    return round(fit.fun)

targets={}
for line in open('witnesses.jsonl'):
    r=json.loads(line)
    if r['forced']: targets[r['mode'],r['depths']]=r
total=0
for q in csv.DictReader(open('quartets.csv')):
    if not q['possible']:continue
    R=[raw[int(i)] for i in q['depths'].split('-')]
    if q['mode']=='pooled':R=[r[:2]+[sum(r[2:5]),r[-1]] for r in R]
    state=classify(R)
    assert state in (1,2)
    witness=targets[q['mode'],q['depths']]['table']
    assert list(map(sum,R))==list(map(sum,witness)) and np.min(witness)>=0
    assert classify(witness)==3-state
    upper=abs(np.array(R)-witness).sum()//2
    lower=min(peak_cost(R,p) for p in sorted(possible[2-state]))
    assert lower==upper==int(q['possible'])==int(q['forced']),(q,lower,upper)
    total+=1
print(total,'matching minima and forced witnesses across',6*total,'candidate orders')
