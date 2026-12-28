"""Audit strict switches by threshold counts and an independent linear program."""
import csv
from fractions import Fraction as F
from collections import defaultdict, Counter
from scipy.optimize import linprog

areas=defaultdict(lambda:defaultdict(Counter))
for row in csv.DictReader(open('raw.csv')):
    if len(row['order'])==3:
        areas[row['area']][row['family']][row['order']]+=1

for name,groups in sorted(areas.items()):
    counts=sum(groups.values(), Counter())
    if counts.total()<30 or len(groups)<3: continue
    (leader,n),(_,second)=counts.most_common(2)
    assert n>second
    sizes=sorted({1}|{v.total() for v in groups.values()})
    constraints=[]
    for i,(a,b) in enumerate(zip(sizes,sizes[1:])):
        for pair in [(-1,1),(a,-b)]:
            row=[0]*len(sizes)
            row[i:i+2]=pair
            constraints.append(row)
    moves=[]
    for rival in sorted(set(counts)-{leader}):
        coeff=Counter()
        benefits=[]
        for v in groups.values():
            delta=v[leader]-v[rival]
            coeff[v.total()]+=delta
            benefits.append(delta*(1-F(1,v.total())))
        benefits.sort(reverse=True)
        gap=n-counts[rival]
        k=next((k for k in range(1,len(groups)+1) if sum(benefits[:k])>gap),None)
        solution=linprog([coeff[s] for s in sizes],constraints,[0]*len(constraints),
                         bounds=[(1,1)]+[(0,1)]*(len(sizes)-1))
        assert solution.success
        moves.append((gap-sum(benefits),k or 999,solution.fun,rival))
    print(name,counts.total(),leader,round(float(min(moves)[0]),5),
          min(t[1] for t in moves),round(min(t[2] for t in moves),5))

