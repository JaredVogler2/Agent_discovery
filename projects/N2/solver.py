"""Exact inverse-rating drift certificates. Inputs ordered by increasing time."""
from fractions import Fraction as Q
from itertools import pairwise
from typing import NamedTuple


class Box(NamedTuple):
    t:int
    a:Q
    b:Q
    L:int
    U:int


def arcs(x):
    # Edges (tail,head,required stage difference,elapsed time,order flag)
    for i,p in enumerate(x):
        assert p.a<=p.b and p.L<=p.U
        if i:
            dt=p.t-x[i-1].t
            assert dt>0
            yield i-1,i,0,dt,False
            yield i,i-1,0,dt,False
        for j,q in enumerate(x):
            if i!=j and p.b<=q.a:
                yield j,i,p.L-q.U,abs(p.t-q.t),True


def potential(n,edges):
    # Maximal lower-bound closure or a strict positive cycle from its predecessor tree.
    dist=[0]*n
    prev=[None]*n
    for step in range(n):
        last=None
        for e in edges:
            i,j,w=e[:3]
            if dist[i]+w>dist[j]:
                dist[j]=dist[i]+w
                prev[j]=e
                last=j
        if last is None:return dist,[]
    i=last
    for _ in range(n):i=prev[i][0]
    cycle=[]
    while True:
        cycle.append(prev[i])
        i=prev[i][0]
        if i==cycle[0][1]:break
    assert sum(e[2] for e in cycle)>0
    return None,list(reversed(cycle))


def rate(n,edges,total=None):
    # For a fixed total budget, variable v is the free rate, common=total-v.
    # Otherwise v is the common rate and free=0.
    D=total.denominator if total is not None else 1
    N=total.numerator if total is not None else 0
    affine=[]
    for i,j,g,d,order in edges:
        if total is None:A,B=g,d*(not order)
        elif order:A,B=g*D,d*D
        else:A,B=-N*d,-d*D
        affine.append((i,j,A,B,order))
    v=Q(0)
    cert=[]
    rounds=0
    while True:
        r,s=v.numerator,v.denominator
        test=[(i,j,A*s-r*B,A,B,o) for i,j,A,B,o in affine]
        z,cycle=potential(n,test)
        rounds+=1
        if z is not None:
            return v,[Q(x,D*s) for x in z],cert,rounds
        a=sum(e[3] for e in cycle)
        b=sum(e[4] for e in cycle)
        assert b>0 and a*s>b*r
        v=Q(a,b)
        assert total is None or v<=total
        cert=[(i,j,flag) for i,j,_,_,_,flag in cycle]


def witness(x,z,free,common):
    """Select exact discharges and stage values and verify every pair inequality."""
    n=len(x)
    assert all(abs(z[i]-z[i-1])<=common*(x[i].t-x[i-1].t) for i in range(1,n))
    levels=sorted(set(v for p in x for v in (p.a,p.b)))
    step=min((Q(b-a) for a,b in pairwise(levels)),default=Q(1))/(n+1)
    low=[p.L-c for p,c in zip(x,z)]
    high=[p.U-c for p,c in zip(x,z)]
    chosen=[Q(p.a) for p in x]
    for i in sorted(range(n),key=low.__getitem__):
        p=x[i]
        for j,q in enumerate(x):
            if low[i]-high[j]>free*abs(p.t-q.t):
                chosen[i]=max(chosen[i],chosen[j]+step)
        assert p.a<=chosen[i]<=p.b
    base=[max(low[j]-free*abs(p.t-q.t) for j,q in enumerate(x)
              if chosen[j]<=chosen[i]) for i,p in enumerate(x)]
    h=[a+b for a,b in zip(z,base)]
    for i,p in enumerate(x):
        assert p.L<=h[i]<=p.U
        assert all(chosen[j]>chosen[i] or base[j]-base[i]<=free*abs(p.t-q.t)
                   for j,q in enumerate(x))
    return chosen,h


def solve(x,verify=True):
    edges=list(arcs(x))
    F,head,tail=max(((Q(g,d),i,j) for j,i,g,d,o in edges if o and g>0),default=(Q(0),-1,-1))
    if F==0:
        C=R=F
        z=w=[Q(0)]*len(x)
        cc=rc=[]
        ci=ri=0
    else:
        C,z,cc,ci=rate(len(x),edges)
        R,w,rc,ri=rate(len(x),edges,F)
    assert 0<=R<=F<=C and ((C==F)==(R==0))
    models={'free':(F,Q(0),[Q(0)]*len(x)),'common':(Q(0),C,z),'mixed':(R,F-R,w)}
    certificates={}
    if verify:
        for tag,(free,s,z0) in models.items():
            if tag!='free' and z0==models['free'][2] and free==F:
                q,h,_=certificates['free']
            else:q,h=witness(x,z0,free,s)
            certificates[tag]=q,h,z0
    return F,C,R,(head,tail),cc,rc,certificates,ci,ri
