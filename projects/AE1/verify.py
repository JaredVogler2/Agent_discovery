"""Finite height DP compared with binary projections and sharp decisions."""
from itertools import product
from bounds import requirements,compare

def brute(data,T,R):
    # Clip to [-1,1], which keeps all observations and both cut labels.
    states={(None,())}
    for x in data:
        states={(z,w+(int(z>=T),)) for y,w in states for z in (range(-1,2) if x is None else [x])
                if y is None or abs(z-y)<=R}
    return {w for z,w in states}

def project(data,T,R):
    obs=[(i,x) for i,x in enumerate(data) if x is not None]
    if any(abs(x-y)>(j-i)*R for (i,x),(j,y) in zip(obs,obs[1:])):return set()
    choices=[None if x is None else [int(x>=T)] for x in data]
    for i,p,n in requirements(data,T):
        choices[i]=[k for k,r in enumerate([n,p]) if r<=R]
    return set(product(*choices))

def phases(words):
    return set((sum(w[::2]),sum(w[1::2])) for w in words)

def endpoints(phase):
    return [(min(g),max(g)) for g in zip(*phase)]

profiles=set()
cases=bad=0
for n in range(1,7):
    for data in product((-1,0,1,None),repeat=n):
        if all(x is None for x in data):continue
        for R,T in product([1,2],[0,1]):
            cases+=1
            actual=brute(data,T,R)
            assert actual==project(data,T,R)
            bad+=int(not actual)
            if n==4 and T==0 and actual:profiles.add(frozenset(actual))
print('projection tests',cases,'incompatible',bad,'distinct nonempty length-4 pattern sets',len(profiles))
calls=0
for p,q in product(profiles,repeat=2):
    A,B=phases(p),phases(q)
    for i,row in enumerate(compare(endpoints(A),endpoints(B))):
        vals=[(x[i]-y[i],sum(x)-sum(y)) for x,y in product(A,B)]
        flags={int(a>0>b)-int(a<0<b) for a,b in vals}
        assert row['pos_possible']==(1 in flags) and row['neg_possible']==(-1 in flags)
        assert row['forced']==(int(flags=={1})-int(flags=={-1}))
        assert (row['forced']!=0)==(0 not in flags)
        calls+=1
print('joint calls',calls)
