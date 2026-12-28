"""Generate constructive integer certificates, one per confirmed feasibility claim."""
from analyze import load,solve
from math import lcm
from itertools import combinations
from fractions import Fraction
import csv
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint


def fit(obs,weights):
    # Integer planting percentages for a known small-denominator weight vector
    weeks=np.arange(min(t for s,t in obs)-7,max(t for s,t in obs)+2)
    A=[]; lo=[]; hi=[]
    def bound(a,x,y):
        A.append(a)
        lo.append(x)
        hi.append(y)
    bound(weeks==weeks[-1],100,100)
    for r in np.diff(np.eye(len(weeks)),axis=0):
        bound(r,0,100)
    for (s,t),v in obs.items():
        if s=='P':
            bound(weeks==t,v[0]-2,v[0]+2)
        else:
            for h in (0,1):
                a=sum(w*(weeks==t-q-h) for q,w in enumerate(weights))
                n=sum(weights)
                bound(a,(v[0]-2)*n if h==0 else 0,100*n if h==0 else (v[0]+2)*n)
    r=milp(np.ones(len(weeks)),integrality=1,bounds=Bounds(0,100),constraints=LinearConstraint(A,lo,hi))
    assert r.success
    return dict(zip(map(int,weeks),map(round,r.x)))


def generate(state,out):
    data=load(state)
    for years in [(y,) for y in data]+list(combinations(data,2)):
        key=(state,years[0],years[-1])
        x,ii,_=solve(data,years,0,'A')
        vals=[Fraction(v).limit_denominator(10000) for v in x.flat]
        k=lcm(*(v.denominator for v in vals))
        assert 100*k<=10**6,k
        for (j,q,i,h),v in zip(np.ndindex(x.shape),vals):
            if v:
                out.writerow([*key,'A',years[j],q,ii[i],h,int(v*k)])
        if years==(2022,2023):
            x,ii,_=solve(data,years,2,'B-')
            w=[Fraction(v/100).limit_denominator(1000) for v in x[0].sum(axis=(1,2))]
            k=lcm(*(v.denominator for v in w))
            weights=[int(v*k) for v in w]
            for y in years:
                P=fit(data[y],weights)
                for t,v in P.items():
                    for q,a in enumerate(weights):
                        if a:
                            out.writerow([*key,'B',y,q,t,'',v*a])
            print('Illinois special weights',weights)
            continue
        result=solve(data,years,2,'B+')
        if result is not None:
            A=[np.ones(6)]
            for y in years:
                obs=data[y]
                ps={t:v[0] for (s,t),v in obs.items() if s=='P'}
                assert len(ps)==max(ps)-min(ps)+1
                for (s,t),v in obs.items():
                    if s=='E':
                        def P(i):
                            return ps.get(i,0 if i<min(ps) else 100)
                        A.append([P(t-q)-v[0]+2 for q in range(6)])
                        A.append([v[0]+2-P(t-q-1) for q in range(6)])
            r=milp(np.ones(6),integrality=1,bounds=Bounds(0,10**6),
                   constraints=LinearConstraint(A,[1]+[0]*(len(A)-1),np.inf))
            assert r.success
            weights=list(map(round,r.x))
            assert sum(weights)<=10**6
            for y in years:
                for q,a in enumerate(weights):
                    if a:
                        out.writerow([*key,'B+',y,q,'','',a])


if __name__=='__main__':
    with open('integer.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('state first second model year q week offset units'.split())
        for state in ('Iowa','Illinois'):
            generate(state,out)
