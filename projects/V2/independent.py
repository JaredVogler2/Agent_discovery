"""Primary independent check by annual sums, rescaled only for final comparison."""
import csv
from fractions import Fraction as F
from statistics import mean
from datetime import date
prices={(int(r['year']),int(r['month'])):r for r in csv.DictReader(open('prices.csv'))}
rows=list(csv.DictReader(open('forecasts.csv')))
def mid(y,m):
    limits=[F(r['percentage']) for r in rows if int(r['year'])==y and int(r['issue'])==m
            and r['item']=='Food at home' and r['regime']=='0']
    assert len(limits)==2
    return mean(limits)
def values(y):
    return [F(prices[y,m]['home']) for m in range(1,13)]
for k in (8,7):
    paired=[]
    for y in range(2009,2023):
        if any(not prices[yr,m]['home'] for yr in (y-1,y) for m in range(1,13)):continue
        if date.fromisoformat(prices[y-1,12]['released'])>date(y,1,22):continue
        if any(date.fromisoformat(prices[y,m]['released'])>date(y,9,22) for m in range(1,k+1)):continue
        p=values(y-1)
        a=values(y)
        target=100*(sum(a)/sum(p)-1)
        f=mid(y,1)
        T=mean(p)*(1+f/100)
        obs=sum(a[:k])
        old=[k*T,sum(p[:k])*T/mean(p),k*p[-1]+(T-p[-1])*k*(k+1)/13]
        oracle=[100*((12*T-prefix+obs)/sum(p)-1) for prefix in old]
        err=max(F(0),min(oracle)-target,target-max(oracle))
        paired.append((y,abs(f-target),abs(mid(y,9)-target),err))

    assert len(paired)==14
    scale=F(12,12-k)
    gains=[(r[3]-r[2])*scale for r in paired]
    loo=[(sum(gains)-g)/(len(gains)-1) for g in gains]
    print(k,'annual January September oracle, remaining gains mean min-omit max-omit')
    print(*(f'{float(v):.9f}' for v in [*(mean(row[i] for row in paired) for i in range(1,4)),mean(gains),min(loo),max(loo)]))
    print('wins',sum(g>0 for g in gains),'ties',gains.count(0))
    print("omission with least gain",paired[loo.index(min(loo))][0])
