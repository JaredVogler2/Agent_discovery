"""Exhaust all cell counts and all marked multiplicities, at T=7."""
from itertools import product
from sharp import sharp
from ledger import capacity
from math import floor

def oracle(C,X):
    N,r,c=C
    Y,u,v=X
    best=-1
    for i in range(max(0,r+c-N),min(r,c)+1):
        cells=i,r-i,c-i,N-r-c+i
        for marks in product(*(range(n+1) for n in cells)):
            # Double scalar x to capture midpoints of open integer intervals.
            lo,hi=0,2*Y
            for n,k,b,s in zip(cells,marks,(0,u,v,Y-u-v),(1,-1,-1,1)):
                offset=2*(2*k-b)+int(n>k)
                if s==1: lo=max(lo,offset)
                else: hi=min(hi,-offset)
                if n==0:
                    lo=max(lo,-2*s*b)
                    hi=min(hi,-2*s*b)
            if lo<=hi: best=max(best,sum(marks))
    return best

def triples(last):
    for total in range(last+1):
        for a,b in product(range(total+1),repeat=2):
            yield total,a,b

checked=feasible=gaps=0
for C,X in product(triples(5),triples(8)):
    exact=oracle(C,X)
    test=sharp(C,X,2)
    checked+=1
    assert exact==(-1 if test is None else test[0]),(C,X,exact,test)
    if test is not None:
        feasible+=1
        gaps+=exact<floor(min(capacity(C,X,2)))
print('all',checked,'feasible',feasible,'strictly below floor(U)',gaps)
