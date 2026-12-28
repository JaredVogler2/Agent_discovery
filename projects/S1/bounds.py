"""Reproduce Illinois inequalities with integer arithmetic only."""
import csv
from datetime import date, timedelta

with open('Illinois.csv') as f:
    observations = {(date.fromisoformat(r['sunday']),r['stage']):int(r['current'])
                    for r in csv.DictReader(f) if r['current']}

def bound(day, lower):
    t = date.fromisoformat(day)
    e = observations[t,'E']
    out = []
    for q in range(6):
        d = t - timedelta(weeks=q+int(lower))
        p = observations.get((d,'P'),0 if lower else 100)
        out.append(max(0,p-2)-e-2 if lower else e-2-min(100,p+2))
    return out

a = bound('2023-04-30',True)
b = bound('2024-05-19',False)
c = bound('2024-05-26',False)
d = bound('2025-05-18',False)
for row in (a,b,c,d):
    print(row)
for joint in ([5*x+y+z for x,y,z in zip(a,b,c)], [8*x+3*w for x,w in zip(a,d)]):
    print(joint)
    assert min(joint)>0

# Construct an explicit finite daily schedule for the unresolved pair.
# One unit is 1/4800 of area. Each 1% planted has 1,34,13 units.
from collections import Counter
for year,first,curve in [(2022,17,[5,15,57,80,91,96,96,96,100]),
                         (2023,15,[8,16,38,71,82,89,93,96,96,96,100])]:
    def sunday(i):
        jan=date(year,1,1)
        return jan+timedelta(days=(6-jan.weekday())%7+7*i)
    cohorts=Counter()
    for i,(a,b) in enumerate(zip([0]+curve,curve),first):
        for q,w in enumerate((1,34,13)):
            cohorts[i,q]=(b-a)*w
    daily=[]
    emerged=0
    pending=0
    for t in range(first,29):
        emerged+=pending
        pending=0
        low=48*(observations.get((sunday(t),'E'),0)-2)
        for q in range(3):
            n=cohorts[t-q,q]
            take=min(n,max(0,low-emerged))
            # Monday plus four days lands on Friday, Sunday spills to Thursday.
            daily.extend([(sunday(t-q)-timedelta(days=6),7*q+4)]*take)
            daily.extend([(sunday(t-q),7*q+4)]*(n-take))
            emerged+=take
            pending+=n-take
    assert len(daily)==4800
    for (d,stage),value in observations.items():
        if d.year==year:
            count=sum(p+timedelta(days=delay if stage=='E' else 0)<=d for p,delay in daily)
            assert abs(count-48*value)<=96,(d,stage,count,value)
    print(year,sorted(Counter(delay for _,delay in daily).items()))
