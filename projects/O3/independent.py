"""Independent audit by interior Gaussian quadrature on each smooth piece."""
import csv
from math import sqrt
from statistics import mean
from functools import cache

def phi(x):
    return x - 30 if 30 < x <= 60 else 0

@cache
def average(x):
    nodes = sorted({-10, 0, 10} | {v-x for v in [30,60] if abs(v-x)<10})
    total = 0
    for a,b in zip(nodes,nodes[1:]):
        for sign in (-1,1):
            t = (a+b)/2 + sign*(b-a)/(2*sqrt(3))
            total += (b-a)/2 * phi(x+t)*(10-abs(t))/100
    return total

def delta(f,g,i):
    a,b = g[i-1],g[i]
    return f(a+b)-f(a)-f(b)

rows=[]
for r in csv.DictReader(open('geometry.csv')):
    if r['origin']!='0': continue
    g,e = [list(map(int,r[k].split())) for k in ['gaps_deg','offset_ndeg']]
    fine = [x*10**9+e[(i+1)%len(e)]-e[i] for i,x in enumerate(g)]
    assert min(fine)>0 and sum(fine)==180*10**9
    for i,x in enumerate(g):
        y = delta(lambda z:phi(z/10**9),fine,i)
        rows.append((60 in (x,g[i-1],x+g[i-1]),y,delta(phi,g,i),delta(average,g,i)))
for subset in (rows,[v for v in rows if v[0]]):
    errors=[mean((r[1]-r[k])**2 for r in subset) for k in (2,3)]
    print(len(subset), *errors, 1-errors[1]/errors[0])
