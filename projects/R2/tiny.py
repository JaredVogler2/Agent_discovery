"""Exhaust the registered discrete stress sets."""
from itertools import product
from ledger import groups,verify,capacity
from math import floor

alphabet=list(product((0,1),(0,1),(1,2,3)))
print('length lists aggregates eligible looser_than_alphabet')
for C in range(6):
    values={}
    for items in product(alphabet,repeat=C):
        count=(C,sum(i for i,j,x in items),sum(j for i,j,x in items))
        excess=(sum(x for i,j,x in items),sum(i*x for i,j,x in items),sum(j*x for i,j,x in items))
        key=(count,excess)
        values[key]=max(values.get(key,0),sum(x>=2 for i,j,x in items))
    eligible=loose=0
    for (n,x),actual in values.items():
        U=floor(min(capacity(n,x,2)))
        assert actual<=U
        loose+=actual<U
        if all(c!=1 for s in groups(n) for c in s):
            verify(n,x,2)
            eligible+=1
    print(C,len(alphabet)**C,len(values),eligible,loose)
trials=0
for C in range(8):
    for N in range(1,6):
        for k in range(C+1):
            v=set()
            for labels in product(range(N),repeat=C):
                trials+=1
                v.add(sum(labels[:k].count(i)>=2 for i in range(N)))
            assert min(v)==int(k>N) and max(v)==min(N,k//2)
print('account assignments',trials)
