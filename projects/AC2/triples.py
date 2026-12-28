"""Registered subset and tenths-grid tests for nominal margins."""
import csv
import random
import itertools
from fractions import Fraction as F
from collections import Counter
from solve import solve,balance

def certificate(events,source,index,writer):
    value=solve(events,'main')[0]
    assert (value==F(11,40))==balance(events)
    pool=set()
    for s in (-1,1):
        vals=[d for t,d in events if s==t]
        if vals:pool.update([(s,min(vals)),(s,max(vals))])
    pool=sorted(pool if source=='new' else events)
    best=None
    for k in (1,2,3):
        for subset in itertools.combinations(pool,k):
            m=solve(subset,'main')[0]
            assert m<=value
            if m==value and best is None:best=subset
    assert best is not None
    def code(seq):return ' '.join(f'{s}:{d}' for s,d in seq)
    writer.writerow((source,index,code(events),value,len(best),code(best)))
    return len(best)

def fresh():
    rng=random.Random(20261228)
    for i in range(1,121):
        vals=[rng.randint(-40,40) for _ in range(10)]
        if i>60:vals=[abs(d) or 1 for d in vals]
        yield tuple((s,F(d,10)) for s,d in zip([1]*5+[-1]*5,vals))

if __name__=='__main__':
    prior={}
    with open('inputs.csv') as f:
        for row in csv.DictReader(f):
            seq=tuple(zip(*(map(int,row[h].split()) for h in ('signs','contrasts'))))
            prior.setdefault(tuple(sorted(set(seq))),row['id'])
    with open('triples.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['source','id','events','margin','size','certificate'])
        old=Counter()
        for seq,i in prior.items():
            size=certificate(seq,'old',i,writer)
            old[size]+=1
            if set(seq)=={(1,-4),(1,4),(-1,0)}:assert size==3
        print('old',sorted(old.items()))
        new=list(fresh())
        for label,sl in [('new signed',new[:60]),('new absolute',new[60:])]:
            counts=Counter()
            for i,seq in enumerate(sl,1 if label=='new signed' else 61):
                size=certificate(seq,'new',i,writer)
                counts[size]+=1
            print(label,sorted(counts.items()),'maximal',sum(balance(seq) for seq in sl))
