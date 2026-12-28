"""Integer and rational constructions for the interruption ledger."""
from math import ceil
from fractions import Fraction as Q

def groups(triple):
    a,b,c=triple
    return ((b,a-b),(c,a-c))

def capacity(counts,excess,g):
    return [sum(min(n,Q(x,g)) for n,x in zip(c,e)) for c,e in zip(groups(counts),groups(excess))]

def split(a,b):
    return [min(a,b[0]),max(0,a-b[0])]

def table(r,c):
    assert sum(r)==sum(c) and min(r+c)>=0
    u=split(r[0],c)
    return [u,[c[j]-u[j] for j in (0,1)]]

def witness(counts,excess,g):
    """Return an explicit compressed feasible history in each label cell.

    Elements (k,n,x) give k designated records with excess g, n
    residual records each with excess x>0, or x=0 when n=0.
    """
    ns=groups(counts)
    xs=groups(excess)
    active=[[int(n>0) for n in side] for side in ns]
    reserved=[[i*j for j in active[1]] for i in active[0]]
    free=[[n-a*sum(active[1-i]) for n,a in zip(ns[i],active[i])] for i in (0,1)]
    assert all(n>=0 for part in free for n in part)
    assert all((n>0)==(x>0) and x>=0 for c,e in zip(ns,xs) for n,x in zip(c,e))
    caps=[[min(f,max(0,ceil(Q(x,g))-1)) for f,x in zip(rem,e)] for rem,e in zip(free,xs)]
    k=min(map(sum,caps))
    marked=[split(k,side) for side in caps]
    longs=table(*marked)
    extras=table(*[[n-h for n,h in zip(f,m)] for f,m in zip(free,marked)])
    rem=[[x-g*h for x,h in zip(e,m)] for e,m in zip(xs,marked)]
    total=sum(rem[0])
    cells=[]
    for i in (0,1):
        row=[]
        for j in (0,1):
            n=extras[i][j]+reserved[i][j]
            x=Q(rem[0][i]*rem[1][j],total*n) if n else Q(0)
            assert (n>0)==(x>0)
            row.append((longs[i][j],n,x))
        cells.append(row)
    return cells

def verify(counts,excess,g):
    cells=witness(counts,excess,g)
    for i,side in enumerate([cells,list(zip(*cells))]):
        for j,part in enumerate(side):
            assert sum(k+n for k,n,x in part)==groups(counts)[i][j]
            assert sum(k*g+n*x for k,n,x in part)==groups(excess)[i][j]
    longcount=sum(k+n*(x>=g) for part in cells for k,n,x in part)
    U=min(capacity(counts,excess,g))
    assert U-4<=longcount<=U
    return longcount
