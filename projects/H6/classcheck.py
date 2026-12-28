"""Test the larger family using SciPy Hermite pieces and sampled LP relaxations."""
from math import sqrt
from fractions import Fraction as F
from itertools import product
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import linprog
from inputs import G,H,Q,dates,save
from check import apparent

def cases():
    for g in G:
        prior=set(H)
        new={g*r for r in (F(1,2),F(2),F(201,100),F(8),F(100))}
        for h,q in product(sorted(prior|new),(0,*Q)):
            yield g,h,q,int(h in prior)

def extremum(model,i,q,maximize):
    # Bin start measured from the left end of interval i.
    width=model.x[i+1]-model.x[i]
    a,b,c,_=model.c[:,i]
    A=3*a
    B=3*a*q+2*b
    C=a*q*q+b*q+c
    test=[0,width-q]
    if A and 0<-B/(2*A)<width-q:
        test.append(-B/(2*A))
    return (max if maximize else min)(C+B*x+A*x*x for x in test)

def verify(model,y):
    assert np.max(abs(model(model.x)-y))<1e-9
    for i,w in enumerate(np.diff(model.x)[:-1]):
        a,b,c,d=model.c[:,i]
        assert abs(((a*w+b)*w+c)*w+d-model.c[3,i+1])<1e-9
        assert abs((3*a*w+2*b)*w+c-model.c[2,i+1])<1e-9
    return min(extremum(model,i,0,False) for i in range(len(model.x)-1))

def challenge(x,t,q,c):
    # Build the affine basis simultaneously, with zero slopes as column 0.
    idx=len(t)
    model=CubicHermiteSpline(t,np.column_stack([x]*(idx+1)),np.column_stack([np.zeros(idx),np.eye(idx)]))
    sites=np.concatenate([np.linspace(a,b,33) for a,b in zip(t,t[1:])])
    limits=-model(sites,1)
    left=np.linspace(0.,1-q,33)
    internal=np.r_[left,t[4]+left,c-q/2,t[5]-c-q/2]
    checks=(model(internal+q)-model(internal))/q if q else model(internal,1)
    objective=np.r_[np.zeros(idx),1]
    vals=[]
    for values in (checks,checks[:-2]):
        A=np.vstack([np.column_stack((limits[:,1:]-limits[:,0,None],np.zeros(len(limits)))),
                     np.column_stack((values[:,1:]-values[:,0,None],-np.ones(len(values))))])
        b=-np.r_[limits[:,0],values[:,0]]
        sol=linprog(objective,A,b,bounds=(None,None),method='highs')
        assert sol.success
        vals.append(sol.fun)
    return vals

def run():
    rows=[]
    for g,h,width,prior in cases():
        q=float(width)
        x,t=map(lambda z:np.array(z,dtype=float),dates(g,h))
        delta=max(0.,1-3*float(g/(g+h)))
        c=(2-sqrt(1-3*q*q/4))/3
        pred=1+delta*(1-2*c)
        outer=1-delta*(6*c-2)/(4-6*c)
        inside=1-delta
        direct=CubicHermiteSpline(t,x,[1,1,outer,inside,inside,outer,1,1])
        inverted=CubicHermiteSpline(x,t,np.ones(8))
        mind=verify(direct,x)
        mini=verify(inverted,t)
        assert mind>=-1e-9 and mini>=1-1e-9
        best=max(extremum(direct,i,q,True) for i in (2,4))
        lp,plain=challenge(x,t,q,c)
        rows.append((g,h,width,prior,pred,best,mind,mini,lp,plain))
    save('classes.csv','g H q prior_geometry predicted achieved min_derivative min_age_derivative LP grid_LP',rows)
    print(len(rows),'cases')
    for i in (5,8,9):
        print(i,'max absolute error',max(abs(r[4]-r[i]) for r in rows),'outside 1e-7',sum(abs(r[4]-r[i])>1e-7 for r in rows))

    x,t=map(lambda z:np.array(z,dtype=float),dates(1,F(9,10)))
    findings=[r for r in apparent(x,t,1,.9) if r[2]=='1/8']
    save('posthoc.csv','g H q flank method guarantee possible endpoint_low endpoint_high actual_low actual_high grid_min grid_max rate_max rate_error',findings)
    for r in findings:
        print(r[:7])

if __name__=='__main__':
    run()
