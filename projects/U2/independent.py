"""Dual threshold for uniform-within-chain calendar control."""
import csv,sys
from math import fsum,log,sqrt
import decimal as d

D=d.Decimal
d.getcontext().prec=50
rows=list(csv.DictReader(open(sys.argv[1]+'-chains.csv')))
a=[1/D(r['weeks']) for r in rows]
b=[D(r['b']) for r in rows]
k=2*D(40).ln()
# Enumerate active prefixes and solve the corresponding quadratic.
for stop in sorted(set(a)):
    J=[i for i,v in enumerate(a) if v<=stop]
    P,Q,R=[sum(a[i]**p/b[i] if p else 1/b[i] for i in J) for p in range(3)]
    disc=Q*Q-P*(R-k)
    if disc<0:continue
    lam=(Q+disc.sqrt())/P
    if all((v<lam)==(i in J) for i,v in enumerate(a)):break
else:
    raise ValueError('no active set')
w=[max(D(0),lam-x)/y for x,y in zip(a,b)]
s=sum(w)
w=[v/s for v in w]
bias=sum(x*y for x,y in zip(w,a))
radius=(k*sum(x*x*y for x,y in zip(w,b))).sqrt()
assert abs(lam-bias-radius)<D('1e-35')
print(len(J),sum(int(rows[i]['pairs']) for i in J),'bias, radius, total',*(f'{v:.10f}' for v in [bias,radius,lam]))
for col in list(rows[0])[3:]:
    avg=sum(v*D(r[col]) for v,r in zip(w,rows))
    print(col,*(f'{v:.10f}' for v in [avg,avg-lam,avg-bias-radius*D(2).sqrt()]))
