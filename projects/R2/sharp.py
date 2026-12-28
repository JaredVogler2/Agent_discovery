"""Exact maximum by threshold residues and integer difference enumeration."""
from fractions import Fraction as Q
from math import floor,ceil

signs=(1,-1,-1,1)

def intercepts(v):
    a,b,c=v
    return (0,b,c,a-b-c)

def score(c,x,g):
    assert (c==0 and x==0) or (c>0 and x>0)
    if x>=g*c: return c
    return ceil(Q(x,g))-1

def evaluate(C,X,g,n,x):
    counts=[a+s*n for a,s in zip(intercepts(C),signs)]
    extra=[a+s*x for a,s in zip(intercepts(X),signs)]
    marked=[score(a,b,g) for a,b in zip(counts,extra)]
    for a,b,k in zip(counts,extra,marked):
        if k==a:
            if a: assert Q(b,a)>=g
        else:
            assert 0<Q(b-g*k,a-k)<g
    return sum(marked)

def sharp(C,X,g):
    assert g>0
    if any(not 0<=v<=a for a,b,c in (C,X) for v in (a,b,c)): return None
    b=intercepts(C)
    base=intercepts(X)
    # Include the residue of each zero of an affine cell.
    points=sorted({Q(-s*a)%g for s,a in zip(signs,base)})
    assert points[0]==0
    residues=points+[(u+v)/2 for u,v in zip(points,points[1:]+[g])]
    best=None
    for r in residues:
        y=[Q(a+s*r,g) for a,s in zip(base,signs)]
        f=[floor(v) for v in y]
        lo=max(-f[0],-f[3])
        hi=min(f[1],f[2])
        if lo>hi: continue
        # Boundaries can have a different support from the strict interior.
        ranges=[(lo,lo),(lo+1,hi-1),(hi,hi)] if lo<hi else [(lo,lo)]
        for a,z in ranges:
            if a>z: continue
            low=0
            high=C[0]
            for s,v,j in zip(signs,y,b):
                positive=v+s*a>0
                if positive and s>0: low=max(low,1-j)
                elif positive: high=min(high,j-1)
                else:
                    low=max(low,-s*j)
                    high=min(high,-s*j)
            if low>high: continue
            first,last=low-z,high-a
            candidates={first,last}
            for s,u,v in zip(signs,b,f):
                t=s*(v-u)
                candidates.update((t-1,t,t+1))
            for d in candidates:
                if first<=d<=last:
                    q=max(a,low-d)
                    n=d+q
                    assert low<=n<=high and a<=q<=z
                    x=q*g+r
                    result=evaluate(C,X,g,n,x),n,x
                    if best is None or result>best: best=result
    return best
