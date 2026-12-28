"""Annual absolute losses computed directly as unobserved deviations from the last price."""
from fractions import Fraction as F
import csv
from statistics import mean

P={(int(r['year']),int(r['month'])):F(r['home']) for r in csv.DictReader(open('prices.csv'))}
ers=list(csv.DictReader(open('forecasts.csv')))
def nearest_half(x):
    # round 2|x| to integer, ties upwards
    return (1 if x>=0 else -1)*F((2*abs(x)+F(1,2))//1,2)

for k in [8,7]:
    scores=[]
    for y in range(2009,2023):
        base=sum(P[y-1,m] for m in range(1,13))
        actual=100*sum(P[y,m]-P[y-1,m] for m in range(1,13))/base
        miss=100*sum(P[y,k]-P[y,m] for m in range(k+1,13))/base
        bounds=[F(v['percentage']) for v in ers if v['item']=='Food at home' and int(v['year'])==y and v['issue']=='9']
        assert len(bounds)==2
        scores.append((abs(mean(bounds)-actual),abs(miss),abs(nearest_half(actual+miss)-actual)))
    print('observed',k,'ERS, carry, rounded carry',*[round(float(mean(s)),8) for s in zip(*scores)])
    for i in (1,2):
        gain=[s[0]-s[i] for s in scores]
        worst=(sum(gain)-max(gain))/(len(gain)-1)
        print('wins, lowest omission gain',sum(g>0 for g in gain),round(float(worst),8))
        if i==1:print('independent phase critical spacing',round(float(2*worst),8))
