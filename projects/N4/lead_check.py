"""Independent N4 calculation from complete blocks. Exact decimal scaling."""
import csv,gzip
from decimal import Decimal
from datetime import date,timedelta
from fractions import Fraction as Q
from collections import defaultdict

for panel in ('development','holdout'):
    records=defaultdict(dict)
    with gzip.open(panel+'.csv.gz','rt') as f:
        for y,site,poc,j,*x in list(csv.reader(f))[1:]:
            y,j=int(y),int(j)
            assert (y==2024)==(panel=='holdout')
            key=y,site
            assert j not in records[key] and 0<=j<8 and len(x)==42
            records[key][j]=poc,list(map(Decimal,x))
    scale=10**max(0,max(-v.as_tuple().exponent for series in records.values() for _,r in series.values() for v in r))
    totals=defaultdict(lambda:[0,Q(0),Q(0)])
    for (year,site),series in records.items():
        n=len(series)
        assert n>=4 and len({p for p,r in series.values()})==1
        # Every third day, alternating - and +, with weekday weights scaled by 10.
        # Benchmark uses all 15 unordered pairs, separately in each stratum.
        delta=variance=0
        anchor=date(year,1,[4,5,6,1][year-2021])
        for j,(_,row) in series.items():
            for k in range(7):
                start=date(year,1,1)+timedelta(days=j*42+k)
                weight=2 if start.weekday()<5 else -5
                six=[int(v*scale) for v in row[k::7]]
                i=(anchor-start).days%6
                delta+=weight*(six[(i+3)%6]-six[i])
                variance+=weight**2*sum((v-u)**2 for l,u in enumerate(six) for v in six[l+1:])

        for name in [year,panel]:
            t=totals[name]
            t[0]+=1
            t[1]+=Q(delta**2,(20*n*scale)**2)
            t[2]+=Q(variance,15*(20*n*scale)**2)
    for name,(n,num,den) in sorted(totals.items(),key=lambda v:str(v[0])):
        print(name,n,float(num),float(den),float(num/den))
