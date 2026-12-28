"""Exact cumulative release recursion in integer units, with synthetic controls."""
from fractions import Fraction as F
from itertools import product
from functools import cache
from math import lcm,ceil
import csv
import numpy as np

def settings():
    values=[('1.5','2.5','4'),('.1','.4'),('1.2','2'),('.1','.4'),('.8','1.5'),('.5','1.5','2.5','3.5')]
    return product(*[tuple(map(F,v)) for v in values])

def floor(q,k,C):
    return (k*q*q+max(F(1), (q/C)**2 if C else F(0)))**2

@cache
def scaled(k,C,N):
    M=8*lcm(N,10)
    return np.array([ceil(M*floor(F(j,N),k,C)) for j in range(5*N+1)],dtype=np.int64)

def inputs(z,mode):
    v,a,b,k,C,d=z
    if mode=='head':C=None
    if mode=='no_tail':k=F(0)
    I=d*a+(4-d)*b
    if mode=='uniform':a=b=I/4
    return v,a,b,k,C,d,I

def times(d,i,mode):
    return [F(i),F(i+1)]+([d] if mode!='ends' and i<d<i+1 else [])

def available(v,a,b,I,t):
    return v+max(a*t,I-b*(4-t))

def exact(x):
    assert x.denominator==1
    return x.numerator

def reach(z,mode='full',N=1000):
    v,a,b,k,C,d,I=inputs(z,mode)
    M=8*lcm(N,10)
    units=M//N
    B=scaled(k,C,N)
    q=np.arange(len(B),dtype=np.int64)
    prev=0
    schedule=[]
    for i in range(4):
        cap=np.full(len(B),prev,dtype=np.int64)
        for t in times(d,i,mode):
            water=exact(M*available(v,a,b,I,t))
            debit=q*exact(units*(t-i))
            cap=np.minimum(cap,(water-debit-B)//units)
        if mode=='constant':
            allowed=np.where(cap>=i*q)[0]
            assert len(allowed)
            j=int(allowed[-1])
            prev=(i+1)*j
            schedule=[j]*(i+1)
        else:
            totals=np.where(cap>=0,cap+q,-1)
            j=int(np.argmax(totals))
            trim=prev-int(cap[j])
            for l in range(i-1,-1,-1):
                dec=min(schedule[l],trim)
                schedule[l]-=dec
                trim-=dec
            assert trim==0
            schedule.append(j)
            prev=int(totals[j])
    assert sum(schedule)==prev
    return prev,tuple(schedule)

def audit(z,mode,schedule,N=1000):
    v,a,b,k,C,d,I=inputs(z,mode)
    S=F(0)
    margins=[]
    for i,j in enumerate(schedule):
        q=F(j,N)
        for t in times(d,i,'full'):
            vol=available(v,a,b,I,t)-S-q*(t-i)
            excess=vol-floor(q,k,C)
            if mode!='ends' or t in (i,i+1):assert excess>=0
            margins.append((i,t,q,vol,excess,vol-floor(q,k,None)))
        S+=q
    return margins

def enumerate_rates(z,mode,N=4):
    v,a,b,k,C,d,I=inputs(z,mode)
    levels=[F(q,N) for q in range(5*N+1)]
    max_before=[]
    for i in range(4):
        max_before.append([min(available(v,a,b,I,t)-q*(t-i)-floor(q,k,C) for t in times(d,i,mode)) for q in levels])
    def visit(i,total):
        if i==4:return total
        best=F(-1)
        for q,m in zip(levels,max_before[i]):
            if total>m:break
            best=max(best,visit(i+1,total+q))
        return best
    return exact(N*visit(0,F(0)))
