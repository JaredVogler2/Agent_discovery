"""Recover the probe prediction as an affine extrapolation of other readings."""
from fractions import Fraction as F
from math import factorial
from itertools import permutations

def level(m,days,check=False):
    # Hold out first datum. Use the two terminal readings of station m.
    # Back-substitute predicted station offsets towards 1, tracking every weight.
    a,b=2*m-1,2*m
    weights={b:F(1)}
    for i in range(m-1,-1,-1):
        t=i+1 if i else 0
        frac=F(days[t]-days[a],days[b]-days[a])
        weights={j:z*frac for j,z in weights.items()}
        weights[a]=1-frac
        if i:
            weights[t]=F(1)
            a,b=(m+i-1 if i>1 else 1),t
    weights[0]=F(-1)
    assert len(weights)==2*m+1 and all(weights.values())
    if check:
        edges=[(1,0)]*2+[(i,i+1) for i in range(1,m)]+[(i,0) for i in range(2,m)]+[(m,0)]*2
        for k in range(1,m+1):
            for power in (0,1):
                assert sum(weights[j]*days[j]**power*((x==k)-(y==k)) for j,(x,y) in enumerate(edges))==0
    return 1/sum(map(abs,weights.values()))
def panel(m):
    f=[1,3]+list(range(2,2*m,2))+list(range(5,2*m,2))+[2*m,2*m+1]
    r=f[-2:]+f[2:m+1][::-1]+f[m+1:-2][::-1]+f[:2]
    pool=list(range(1,m))
    path=[2*pool.pop(0 if i%2==0 else -1) for i in range(m-1)]
    z=[1,2*m+1]+path+[i-1 for i in path[1:]]+[2*m-1,2*m]
    for days in (f,r,z):
        assert sorted(days)==list(range(1,2*m+2))
        result=level(m,days,True)
        assert result==level(m,[2*m+2-i for i in days])
        yield result

for m in list(range(2,33))+[64,128]:
    f,r,z=panel(m)
    assert f==F(1,5*3**(m-1)-1) and r==2*3**(m-1)*f
    assert z*factorial(m-2)<=1
    if m<=6:print(m,f,r,z)
for m in [2,3,4]:
    lo,hi=F(1),F(0)
    for days in permutations(range(1,2*m+2)):
        val=level(m,days)
        lo=min(lo,val)
        hi=max(hi,val)
    print('extrema',m,lo,hi)

