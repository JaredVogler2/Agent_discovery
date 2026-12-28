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
