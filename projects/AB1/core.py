"""Chebyshev endpoint obstruction and signed moment witnesses."""
from fractions import Fraction as Q
from math import prod
from mpmath import mp
import csv

mp.dps=85
with open('design.csv') as f:
    spec={r['parameter']:r['values'].split() for r in csv.DictReader(f)}
orders=list(map(int,spec['n']))
gaps=list(map(Q,spec['d']))


def exact(x):
    return mp.mpf(x.numerator)/x.denominator if isinstance(x,Q) else mp.mpf(x)


def fmt(x):
    return mp.nstr(exact(x),60)


def emit(name,header,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)


def bound(n,d):
    if n==2:
        return 1/(1+2*d)**2 if d<=.5 else (1-d)/2
    z=(1+d)/(1-d)
    a,b=1,z
    for _ in range(1,n):
        a,b=b,2*z*b-a
    return 2/(1+b)


def witness(n,d):
    if n==2:
        nodes=[0,d,min(1,d+Q(1,2)),1+d]
    elif n==3:
        nodes=[0,d,(1+3*d)/4,(3+d)/4,1]
    else:
        d=exact(d)
        nodes=[0]+[d+(1-d)*(1-mp.cos(mp.pi*i/n))/2 for i in range(n+1)]
    nodes=list(map(Q if n<=3 else exact,nodes))
    w=[1/abs(prod(x-t for t in nodes if t!=x)) for x in nodes]
    return tuple([(x,y/sum(w[k::2])) for x,y in zip(nodes[k::2],w[k::2])] for k in (0,1))


def moment(P,j):
    return sum(p*x**j for x,p in P)
