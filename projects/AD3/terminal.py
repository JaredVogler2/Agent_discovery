"""Conditional ordered tail on closed intervals with arbitrary common gaps."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb

@lru_cache(None)
def tail(n,b,m,gamma=1):
    if not m:return F(1)
    if m>b:return F(0)
    g=F(gamma)
    assert g>=1
    if g==1:return F(comb(b,m),comb(n,m))
    z=sum(comb(m,j)*comb(n-m,b-j)*g**j for j in range(max(0,m+b-n),m+1))
    return comb(n-m,b-m)*g**m/z

def score(windows,labels):
    # A=1, B=2, both=3, neither=0
    D=[i for i,v in enumerate(labels) if v in (1,2)]
    n,b=len(D),labels.count(2)
    last=max((windows[i][1] for i,v in enumerate(labels) if v&1),default=None)
    if last is None:return n,b,0,0
    k=sum(v==2 and windows[i][0]>last for i,v in enumerate(labels))
    if not k:return n,b,0,0
    c=sorted((windows[i][0] for i in D),reverse=True)[k-1]
    m=sum(windows[i][1]>=c for i in D)
    assert k<=m<=b
    return n,b,k,m

def pval(n,b,m,gamma=1):
    return tail(n,b,m,gamma) if 0<b<n else F(1)
