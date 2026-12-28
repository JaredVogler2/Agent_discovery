"""Follow-up on variable denominators. Calculations in tenths of persons."""
from itertools import product
import csv
from fractions import Fraction
from collections import defaultdict
from model import cost

def loss(v,h):
    return cost(h,v,[0]+list(h),[0]*len(h))

def verify():
    for t in (1,2,3):
        bounds=[(a,b) for b in range(3) for a in range(b+1)]
        count=0
        for v in product(range(3),repeat=t+1):
            losses={h:loss(v,h) for h in product(range(3),repeat=t) if sum(h)}
            for box in product(bounds,repeat=t):
                a,b=zip(*box)
                if not sum(a):
                    continue
                A,B=losses[a],losses[b]
                ans=Fraction(A,sum(b)-B+A)
                brute=min(Fraction(losses[h],sum(h)) for h in product(*(range(i,j+1) for i,j in box)))
                assert ans==brute,(v,a,b,ans,brute)
                count+=1
        print('T',t,'small boxes',count)

def compute(panel,blocks):
    nominal=separate=A=B=total=upper=0
    for l,r in blocks:
        v,h=zip(*panel[(l-2016)*12:(r-2015)*12+1])
        h=h[1:]
        d=[9*x for x in h]
        nominal+=loss([10*x for x in v],d)
        separate+=sum(max(0,x-10*(v[i]+v[i+1])) for i,x in enumerate(d))
        total+=10*sum(h)
        stock=[11*x+5000 for x in v]
        low=[max(0,9*x-5000) for x in h]
        high=[11*x+5000 for x in h]
        assert all(x%10==0 for x in low+high)
        A+=loss(stock,[9*x//10 for x in low])
        B+=loss(stock,[9*x//10 for x in high])
        upper+=sum(high)
    sharp=Fraction(9*A,9*upper-10*(B-A))
    assert Fraction(A,upper)<=sharp<=Fraction(nominal,total)
    return dict(nominal=nominal,separate=separate,total=total,A=A,B=B,upper=upper,
                gain_pp=100*(nominal-separate)/total,conservative_pct=100*A/upper,
                sharp_pct=float(100*sharp),gain5=int((nominal-separate)*20>=total),
                conservative5=int(20*A>=upper),sharp5=int(20*sharp>=1))
verify()
data=defaultdict(list)
with open('inputs/panel.csv') as f:
    for row in csv.DictReader(f):
        data[row['code']].append((int(row['stock']),int(row['hires'])))
pre=(2016,2019)
post=(2022,2025)
rows=[]
for name,blocks in [('full',[(2016,2025)]),('early',[pre]),('shock',[(2020,2021)]),('late',[post]),('omission',[pre,post])]:
    print(name)
    for c,panel in data.items():
        d=compute(panel,blocks)
        rows.append(dict(period=name,code=c,**d))
        if c in ('230000','710000') or d['conservative5']!=d['sharp5']:
            print(c,*(round(d[k],5) for k in ('gain_pp','conservative_pct','sharp_pct')))
    print('leaves >=5 by gain,conservative,sharp',*[sum(d[k] for d in rows if d['code']!='000000' and d['period']==name)
          for k in ('gain5','conservative5','sharp5')])
with open('stress.csv','w') as f:
    w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
