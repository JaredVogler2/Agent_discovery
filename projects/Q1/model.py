"""Closed interval operations and rational interpolation on common knots."""
from fractions import Fraction as Q
from itertools import pairwise
from bisect import bisect_left
from pathlib import Path
from functools import cache
import math,sys

lo,hi=500,12500

def merge(parts):
    out=[]
    for a,b in sorted(parts):
        if out and a<=out[-1][1]:
            out[-1]=(out[-1][0],max(out[-1][1],b))
        else:
            out.append((a,b))
    return tuple(out)

def intersect(a,b):
    return merge((max(l,m),min(u,v)) for l,u in a for m,v in b if l<=v and m<=u)

def width(a,b):
    return max((u-l for l,u in intersect(a,b)),default=Q(0))

def correct(b,m):
    return tuple((m-u,m-l) for l,u in b[::-1])

def read(name):
    with open(Path('inputs')/(name+'.14c'),encoding='latin1') as f:
        return {int(t):(Q(y),Q(s)) for t,y,s in (line.strip().split(',')[:3] for line in f if line.strip() and not line.lstrip().startswith('#'))}

def knots():
    a,b=read('intcal20'),read('marine20')
    def sample(d):
        times=sorted(d)
        def at(t):
            if t in d:return d[t]
            j=bisect_left(times,t)
            l,r=times[j-1:j+1]
            return tuple((x*(r-t)+y*(t-l))/(r-l) for x,y in zip(d[l],d[r]))
        return at
    f,g=sample(a),sample(b)
    return [(t,*f(t),*g(t)) for t in sorted(a.keys()|b.keys()|{lo,hi}) if lo<=t<=hi]

@cache
def data():
    return knots()

def mix(l,r,z):
    return l+z*(r-l)

def clip(low0,low1,high0,high1,x):
    a,b=Q(0),Q(1)
    for l,r in ((low0-x,low1-x),(x-high0,x-high1)):
        if l>0 and r>0:return
        if l>0:a=max(a,l/(l-r))
        if r>0:b=min(b,l/(l-r))
    if a<=b:return a,b

def segment(z,w,lab,u=0,v=0):
    t,a,s,m,r=z
    return t,a+(u-w)*s-lab,a+(u+w)*s+lab,m+(v-w)*r-lab,m+(v+w)*r+lab

def piece(p,q,x):
    t,a,b,c,d=p
    T,A,B,C,D=q
    z=clip(a,A,b,B,x)
    if z is None:return
    l,r=z
    return (mix(t,T,l),mix(t,T,r)),(min(mix(c,C,l),mix(c,C,r)),max(mix(d,D,l),mix(d,D,r)))

def compute(w,lab=20):
    pieces={}
    for p,q in pairwise(segment(z,w,lab) for z in data()):
        x0=max(600,5*math.ceil(min(p[1],q[1])/5))
        x1=min(11500,math.floor(max(p[2],q[2])))
        for x in range(x0,x1+1,5):
            val=piece(p,q,x)
            if val:
                pieces.setdefault(x,[]).append(val)
    return {x:(merge(z[0] for z in parts),merge(z[1] for z in parts)) for x,parts in pieces.items()}
