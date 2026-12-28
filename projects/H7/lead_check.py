"""Independent H7 enumeration over stay multisets, with anonymous assignments."""
from itertools import combinations_with_replacement,product
from collections import defaultdict,Counter
from functools import cache
import gzip

@cache
def histograms(stays,g):
    if not stays:return {()}
    row=set()
    x,y=stays[-1]
    for state in histograms(stays[:-1],g):
        row.add(tuple(sorted((*state,(y,1)))))
        for i,(prev,m) in enumerate(state):
            if prev+g<=x:
                row.add(tuple(sorted((*state[:i],*state[i+1:],(y,m+1)))))
    return row

@cache
def shape(state):
    return tuple(sorted((m for end,m in state),reverse=True))

def priority(a,b,g,k):
    admissions=0
    discharge=0
    trace=[0]*g
    for t in range(7):
        discharge=min(admissions,discharge+b.count(t))
        trace.append(discharge)
        admissions=min(k+trace[t],admissions+a.count(t))
    assert admissions==discharge
    return admissions

def check(n,g):
    truth=defaultdict(set)
    for stays in combinations_with_replacement(types,n):
        a,b=zip(*stays)
        truth[a,tuple(sorted(b))].update(map(shape,histograms(stays,g)))
    # Sorted start and end order gives a feasible FIFO assignment iff a_i<b_i.
    margins=list(combinations_with_replacement(range(6),n))
    assert len(truth)==sum(all(i<=j for i,j in zip(a,b)) for a,b in product(margins,repeat=2))
    partitions={p for m in range(1,n+1) for p in combinations_with_replacement(range(1,n+1),m) if sum(p)==n}
    errors=Counter()
    for (a,b),observed in truth.items():
        F=[max(sum(p[:i]) for p in observed) for i in range(n+1)]
        if any(F[k]!=priority(a,b,g,k) for k in range(n+1)):
            errors['priority']+=1
        predicted={p[::-1] for p in partitions if all(sum(p[-k:])<=F[k] for k in range(1,len(p)+1))}
        if observed!=predicted:errors['histogram']+=1
        repeat={(p,r) for p in range(1,n+1) for r in range(min(p,n-p)+1) if F[r]>=n-p+r}
        if repeat!={(len(p),sum(v>1 for v in p)) for p in observed}:errors['repeat']+=1
    seen=0
    with gzip.open('raw.csv.gz','rt') as f:
        assert next(f).strip()=='gap,starts,ends,counts'
        for line in f:
            if int(line[0])!=g:continue
            _,x,y,hist=line.strip().split(',')
            p=tuple(map(int,hist))
            if sum(p)!=n:continue
            a=tuple(i for i,c in enumerate(x) for _ in range(int(c)))
            b=tuple(i for i,c in enumerate(y,1) for _ in range(int(c)))
            truth[a,b].remove(p)
            seen+=1
    assert not any(truth.values())
    histograms.cache_clear()
    shape.cache_clear()
    print(g,n,len(truth),seen,dict(errors),flush=True)
    assert not errors

types=list(combinations_with_replacement(range(7),2))
types=[(x,y) for x,y in types if x<y]
for g in range(3):
    for n in range(1,7):
        check(n,g)

