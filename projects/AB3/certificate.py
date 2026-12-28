"""Rational verification using independently rounded class depth totals."""
from fractions import Fraction as Q
import csv
from itertools import combinations

def det(rows):
    if not rows: return Q(1)
    return sum((-1)**i*r[0]*det([s[1:] for j,s in enumerate(rows) if i!=j])
               for i,r in enumerate(rows))

with open('field_check.csv') as f:
    A={day:[Q(x)/Q(g) for x in v] for day,g,*v in list(csv.reader(f))[1:]}
days=['20240618','20240702','20240710','20240813']
M=[A[d] for d in days]
c=[(-1)**i*det(M[:i]+M[i+1:]) for i in range(4)]
assert all(c) and all(sum(v*r[j] for v,r in zip(c,M))==0 for j in range(3))
# c.(Ax-1)=-sum(c), hence max discrepancy >= |sum(c)|/||c||_1.
t=abs(sum(c))/sum(map(abs,c))
target=[1+t*(1 if v*sum(c)<0 else -1) for v in c]
x=[det([r[:i]+[u]+r[i+1:] for r,u in zip(M[:3],target)])/det(M[:3]) for i in range(3)]
assert all(Q(2,3)<v<Q(4,3) for v in x)
res={d:abs(sum(u*v for u,v in zip(r,x))-1) for d,r in A.items()}
assert max(res.values())==t and sorted(k for k,v in res.items() if v==t)==days
print('threshold',float(t),'solution',list(map(float,x)))
for d,v,u in zip(days,c,target):
    print(d,float(v/sum(map(abs,c))),float(u))
