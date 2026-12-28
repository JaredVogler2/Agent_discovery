"""Exact probability check by drawing one series at a time."""
import csv,sys
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from math import comb

@cache
def chance(good,bad,left,need):
    if need<=0:return Q(1)
    if good<need or left<need:return Q(0)
    return (good*chance(good-1,bad,left-1,need-1)+
            (bad*chance(good,bad-1,left-1,need) if bad else 0))/(good+bad)

groups=defaultdict(dict)
with open(sys.argv[1]+'-raw.csv') as f:
    reader=csv.reader(f)
    assert next(reader)[2:]==list(map(str,range(1896,1950)))
    for code,series,*nums in reader:
        x=tuple(map(int,nums))
        assert len(x)==54 and min(x)>=0 and series not in groups[code]
        assert x not in groups[code].values()
        assert all(sum(x[k:k+4])>0 for k in range(50))
        groups[code][series]=x
assert min(map(len,groups.values()))>=13
declines=[[sum(20*x[j]<=3*sum(x[j-4:j]) for x in g.values()) for j in range(4,54)]
          for g in groups.values()]
def pair_sum(x):
    return (sum(x)**2-sum(v*v for v in x))/2

for strict in ([False,True] if sys.argv[1] in ("co","ut") else [False]):
    effects=[]
    for m in (11,12,13):
        values=[[chance(k,len(g)-k,m,(3*m//4+1 if strict else m-m//4)) for k in row] for g,row in zip(groups.values(),declines)]
        base=pair_sum([sum(r)/50 for r in values])
        raw=sum(pair_sum(t) for t in zip(*values))/50
        c=(raw-base)/comb(len(groups),2)
        effects.append(c)
        print(m,len(groups),float(raw/comb(len(groups),2)),float(c))
    print('ratio',float(2*effects[1]/(effects[0]+effects[2])))
