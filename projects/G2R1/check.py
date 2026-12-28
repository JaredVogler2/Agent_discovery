import csv
from collections import defaultdict
from fractions import Fraction as F
from math import comb
from enumerate_sets import residual
from formula import fixed,robust

groups=defaultdict(list)
seen=set()
subsets=0
worst=F(0)
for row in csv.DictReader(open('raw.csv')):
    Y,q,k,u,v,n=(int(row[f]) for f in ['Y','quarters','k','u','v','subsets'])
    assert 0<=u<=Y and 0<=v<=Y and u+v==2*Y-k
    h=F(q,4)
    assert n==comb(Y,u)*comb(Y,v)
    key=Y,q,k,u
    assert key not in seen
    seen.add(key)
    subsets+=n
    minimum=F(row['minimum'])
    groups[Y,k,h].append(minimum)
    early,late=(tuple(map(int,row[f].split())) for f in ['early_years','late_years'])
    assert len(early)==u and len(late)==v
    assert all(tuple(sorted(set(g)))==g and set(g)<=set(range(Y)) for g in [early,late])
    assert residual(Y,q,early,late)==minimum
    assert residual(Y,q,list(range(u)),list(range(Y-v,Y)))==minimum
    worst=max(worst,abs(minimum-fixed(Y,k,u,h)))
assert seen=={(Y,q,k,u) for Y in range(2,10) for q in range(1,4)
              for k in range(Y+1) for u in range(Y-k,Y+1)}
print('Retained sets',subsets,'allocations',len(seen),'groups',len(groups),'max error',worst)
assert worst==0
for h in [F(1,4),F(1,2),F(3,4)]:
    failed_even=[]
    failed_one=[]
    for (Y,k,step),values in groups.items():
        if step!=h:
            continue
        low=min(values)
        assert low==robust(Y,k,h) and (low>0)==(k<Y)
        if k<Y and fixed(Y,k,Y,h)>low:
            failed_one.append((Y,k,str(low),str(fixed(Y,k,Y,h))))
        if k<Y and fixed(Y,k,Y-k//2,h)>low:
            failed_even.append((Y,k,str(low),str(fixed(Y,k,Y-k//2,h))))
    print(h,'one-season fails',len(failed_one),failed_one[:1],
          'even fails',len(failed_even),failed_even[:1])
    if h==F(1,2):
        assert failed_one and failed_even

# Post-grid check of the explicit switching inequality in the draft.
for Y,k,h in groups:
    if k>=Y or k<2:
        continue
    m=2*Y-k
    p=Y*(Y-k)
    q=m*m//4
    threshold=F(m*m*(m*m-1-3*p)*(m*m-1-3*q),36*p*q)
    diff=(h+F(k,2))**2-threshold
    observed=fixed(Y,k,Y,h)-fixed(Y,k,Y-k//2,h)
    assert (diff>0)-(diff<0)==(observed>0)-(observed<0)
