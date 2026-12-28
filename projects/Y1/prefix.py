"""Longest weakly unimodal orders via subset and last-row counts."""
from independent import raw,classify
from collections import Counter
from itertools import combinations
import csv
def audit(q):
    rows=[r[:] for r in raw.values()]
    for c,(i,j) in zip(q['flags'],[(8,0),(9,0),(5,5)]): rows[i][j]=int(c)
    if q['coding'] in ['pooled','three']:
        rows=[r[:2]+[sum(r[2:5]),r[-1]] for r in rows]
    if q['coding'] in ['five','three']:rows=[r[1:] for r in rows]
    states=Counter(classify(group) for group in combinations(rows[::-1],4))
    assert [states[i] for i in range(4)]==[int(q[t]) for t in ['none','BC','CB','both']]
    N=list(map(sum,rows))
    large=[[sum(1<<i for i,x in enumerate(rows) if x[t]*N[j]>v*N[i])
           for t,v in enumerate(row)] for j,row in enumerate(rows)]
    paths=Counter((1<<j,j) for j in range(10))
    k=1
    while True:
        extend=Counter()
        for (mask,j),count in paths.items():
            banned=mask
            for high in large[j]:
                if high&mask:banned|=high
            for i in range(10):
                if not banned>>i&1:extend[mask|1<<i,i]+=count
        if not extend:break
        k+=1
        paths=extend
    assert (k,sum(paths.values()),len({m for m,j in paths}))==(
        int(q['length']),2*int(q['orders']),int(q['subsets']))
S=list(csv.DictReader(open('scenarios.csv')))
for q in S:audit(q)
print(len(S),'quartet censuses and maximum lengths, order and subset counts checked')
