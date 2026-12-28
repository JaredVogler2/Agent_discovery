"""Descriptive panel summaries of synthetic scenarios in the paper."""
import csv, sys
from collections import defaultdict

with open('scenarios.csv') as f:
    records=list(csv.DictReader(f))
groups=defaultdict(list)
for r in records:
    groups[r['year'],r['coupling'],r['cap_fraction']].append(r)
out=csv.writer(sys.stdout)
out.writerow('year coupling cap n positive gap20 floor20 low_sum floor_sum high_sum'.split())
for k,group in groups.items():
    flags=[sum(float(r[x])>=.2-1e-10 for r in group if r[x]) for x in ('relative_gap','positive_gap')]
    totals=[round(sum(float(r[x]) for r in group),2) for x in ('low','positive_low','high')]
    out.writerow([*k,len(group),sum(float(r['high'])>1e-9 for r in group),*flags,*totals])
