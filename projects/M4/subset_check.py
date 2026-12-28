"""Independent lower bound using only a finite subset of public inputs."""
import csv
from itertools import combinations
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType

D=[]
for v in csv.DictReader(open('../K2/levels.csv')):
    if (v['unit'],v['hemisphere'],v['month'],v['delta'])==('km2','south','11','7'):
        D.append((int(v['L']),int(v['L'])+int(v['B'])))
assert len(D)==4
d=100000

def solve(offsets):
    samples=[sorted(x for r in offsets for x in range(a+(r-a)%d,b+1,d)) for a,b in D]
    # A variable marks a change of consecutive symbols among sampled points.
    n=0
    clauses=[]
    ids=[]
    for x in samples:
        z=list(range(n+1,n+len(x)))
        ids.append(z)
        c=CardEnc.atmost(z,15,top_id=z[-1],encoding=EncType.totalizer)
        n=c.nv
        clauses.extend(c.clauses)
    for i,j in combinations(range(4),2):
        X,Y=samples[i],samples[j]
        for l,x in enumerate(X):
            # Two sampled values x<=u at i. A single symbol spanning them
            # requires j to separate the last value <=u-d and first >=x+d.
            from bisect import bisect_left,bisect_right
            b=bisect_left(Y,x+d)
            if b==len(Y):continue
            for k in range(l,len(X)):
                a=bisect_right(Y,X[k]-d)-1
                if a<0:continue
                clauses.append(ids[i][l:k]+ids[j][a:b])
                if a>=b:break
    with Solver(name='maplesat',bootstrap_with=clauses) as s:
        assert not s.solve()
        print(sorted(offsets),sum(map(len,samples)),len(clauses),'infeasible')

solve(sorted({x%d for a,b in D for x in (a,b,b+1)}))
