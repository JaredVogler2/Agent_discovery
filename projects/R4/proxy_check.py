"""Exact decimal gross-head comparison at the primary percentile."""
import csv,gzip
from decimal import Decimal as D
from collections import defaultdict
from datetime import date
obs=defaultdict(set)
with gzip.open('hourly.csv.gz','rt') as f:
    for r in csv.DictReader(f):
        t=int(r['unix_ms'])
        if t%3600000 or not r['value_m'] or int(r['quality'])&30 not in {0,2}:continue
        x=D(r['value_m'])
        if x.is_finite() and -50<=x<=150:obs[t//3600000,r['series']].add(x)
def hours(y):return (date(y,1,1)-date(1970,1,1)).days*24
for rounded in [False,True]:
    days={}
    for y in range(2023,2026):
        days[y]=[]
        for start in range(hours(y),hours(y+1),24):
            pair=[(obs[i,'Forebay'],obs[i,'Tailwater']) for i in range(start,start+25)]
            if any(len(a)!=1 or len(b)!=1 for a,b in pair):continue
            h=[next(iter(a))-next(iter(b)) for a,b in pair]
            days[y].append([round(x,6) for x in h] if rounded else h)
    data=sorted(x for d in days[2023] for x in d[:-1])
    threshold=data[(len(data)-1)//10]
    for y in (2024,2025):
        passed=[d for d in days[y] if min(d[::6])>=threshold]
        print(rounded,threshold,y,len(days[y]),len(passed),sum(min(d)<threshold for d in passed),
              sum(min(d)<=threshold-D('0.1') for d in passed))
