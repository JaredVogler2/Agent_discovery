"""Deterministic input generator, one slot per edge."""
from fractions import Fraction as Q

def pairs(m):
    return ([(1,0)]*2 + [(i,i+1) for i in range(1,m)] +
            [(i,0) for i in range(2,m)] + [(m,0)]*2)

def schedule(m,k):
    path=list(range(2,2*m,2))
    interior=[i+1 for i in path[1:]]
    if k=='F':
        t=[1,3]+path+interior+[2*m,2*m+1]
    elif k=='R':
        t=[2*m,2*m+1]+path[::-1]+interior[::-1]+[1,3]
    else:
        assert k=='Z'
        p=[path[j//2] if j%2==0 else path[-1-j//2] for j in range(m-1)]
        t=[1,2*m+1]+p+[i-1 for i in p[1:]]+[2*m-1,2*m]
    assert sorted(t)==list(range(1,2*m+2))
    return t

def matrix(m,t):
    out=[]
    for (i,j),s in zip(pairs(m),t,strict=True):
        inc=[(i==v)-(j==v) for v in range(1,m+1)]
        out.append(inc+[s*x for x in inc])
    return out
