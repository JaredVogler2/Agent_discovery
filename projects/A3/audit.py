"""Audit release consistency, enumerate compatible tables and challenge k<=3."""
from itertools import permutations,product
from fractions import Fraction as F
from math import isqrt
from collections import defaultdict
import csv
from search import ROOT,variance_num,pct,stderr_code

def release(n,t):
    pairs = tuple((pct(n,a),pct(n,b),a-b) for a,b in t)
    assert all(p is not None and q is not None and r for p,q,r in pairs)
    assert all(5*n<=100*abs(a-b)<=25*n for a,b in t)
    assert all(n<=10*x<=9*n for row in t for x in row)
    totals = tuple(map(sum,zip(*t)))
    assert totals[0]!=totals[1]
    v = [variance_num(n,*row) for row in t]
    weights = [F(n**3,s) for s in v]
    effects = [F(a-b,n) for a,b in t]
    W = sum(weights)
    T = sum(w*d for w,d in zip(weights,effects))/W
    Q = sum(w*(d-T)**2 for w,d in zip(weights,effects))
    groups = tuple(sorted((abs(a-b),s) for (a,b),s in zip(t,v)))
    return (pairs,totals,groups,W,Q,abs(T)),T,tuple(stderr_code(n,s) for s in v)

def compatible(n,t):
    target,T,se = release(n,t)
    pairs,totals,groups,W,Q,mag = target
    # Admissible per-study tables before cross-study constraints.
    options = [[(a,a-r) for a in range(n+1)
                if n<=10*a<=9*n and n<=10*(a-r)<=9*n
                and pct(n,a)==pa and pct(n,a-r)==pb] for pa,pb,r in pairs]
    hits = []
    count = 0
    for rows in product(*options):
        count += 1
        if tuple(map(sum,zip(*rows)))!=totals:
            continue
        test,m,code = release(n,rows)
        if test==target:
            hits.append((m,code==se))
    interval = []
    valid = [[s for r,s in groups if r==abs(delta)
              and any(variance_num(n,*ab)==s for ab in opts)]
             for (_,_,delta),opts in zip(pairs,options)]
    for allocation in product(*valid):
        interval.append(sum(F(r,n*s) for (_,_,r),s in zip(pairs,allocation))
                         /sum(F(1,s) for s in allocation))
    assert sorted(set(m for m,_ in hits))==[-mag,mag]
    scale = int(F(49,25)**2/(mag**2*W))+1
    print('n',n,'world A',t,'release',target,'SE (tenths of pp)',se)
    print('combinations',count,'hits',hits,'free interval',min(interval),max(interval))
    print('T pp',float(T*100),'crude pp',float(F(25*(totals[0]-totals[1]),n)),
          'Q',float(Q),'scale',scale,'scaled Q',float(Q*scale))

def check_small():
    # Restricted growth strings give all partitions into magnitude groups.
    cases = 0
    for k in range(1,4):
        for g in product(range(k),repeat=k):
            if any(a>1+max(g[:i],default=-1) for i,a in enumerate(g)):
                continue
            for signs in product((-1,1),repeat=k):
                for p in permutations(range(k)):
                    if any(g[i]!=g[p[i]] for i in range(k)):
                        continue
                    cases += 1
                    # w_i*abs(d_i) is still positive, sign changes by permutation.
                    new = [signs[p.index(i)] for i in range(k)]
                    total = [a+b for a,b in zip(signs,new)]
                    if signs==tuple(new):
                        continue  # identical weighted numerator
                    if any(total):
                        # all uncancelled terms have same sign
                        assert min(total)>=0 or max(total)<=0
                    else:
                        # completely opposite assignments force crude difference zero
                        for z in set(g):
                            assert sum(a for a,h in zip(signs,g) if h==z)==0
    print('small cases',cases)

def main():
    check_small()
    raw = defaultdict(list)
    with (ROOT/'raw.csv').open() as fp:
        for r in csv.DictReader(fp):
            raw[int(r['n']),r['choice'],int(r['world'])].append((int(r['a']),int(r['b'])))
    pool = defaultdict(list)
    for (n,key,w),a in raw.items():
        if w:
            continue
        b = raw[n,key,1]
        A,T,x = release(n,a)
        B,U,y = release(n,b)
        assert A==B and T==-U and T and (key!='stable' or x==y)
        assert tuple(row[-1] for row in (A[0]))==tuple(u-v for u,v in a)
        pool[key].append((n if key=='first' else -abs(T),n,a))
    for key,records in pool.items():
        _,n,a = min(records)
        print(key,len(records))
        compatible(n,a)

if __name__=='__main__':
    main()
