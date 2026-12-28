"""Exact Gordan certificates over Q(sqrt(2),sqrt(3)) for 24 or 4 receivers.
Elements are tuples of coefficients on (1,sqrt2,sqrt3,sqrt6).
"""
from functools import lru_cache
from itertools import combinations

zero=(0,0,0,0)
unit=(1,0,0,0)

def add(u,v):
    return tuple(x+y for x,y in zip(u,v))

def neg(u):
    return tuple(-x for x in u)

def mul(u,v):
    a,b,c,d=u
    e,f,g,h=v
    return (a*e+2*b*f+3*c*g+6*d*h,a*f+b*e+3*c*h+3*d*g,
            a*g+c*e+2*b*h+2*d*f,a*h+d*e+b*g+c*f)

def s2(a,b):
    if a*b<0:
        return (1 if a>0 else -1)*s2(a*a-2*b*b,0)
    return (a+b>0)-(a+b<0)

def sign(u):
    a,b,c,d=u
    p,q=s2(a,b),s2(c,d)
    if p*q>=0:
        return p or q
    return p*s2(a*a+2*b*b-3*c*c-6*d*d,2*a*b-6*c*d)

def cos4(i):
    # 4 cos(pi i/12)
    i=min(i%24,(-i)%24)
    if i>6:
        return neg(cos4(12-i))
    return [(4,0,0,0),(0,1,0,1),(0,0,2,0),(0,2,0,0),(2,0,0,0),(0,-1,0,1),zero][i]

def features(i,n):
    t=i*(24//n)
    return cos4(t),cos4(6-t),cos4(2*t),cos4(6-2*t)

def det(rows):
    if not rows:
        return unit
    total=zero
    for k,v in enumerate(rows[0]):
        if v!=zero:
            term=mul(v,det([row[:k]+row[k+1:] for row in rows[1:]]))
            total=add(total,term if k%2==0 else neg(term))
    return total

@lru_cache(None)
def exact(support,n):
    # Find a cofactor null vector with positive entries for active comparisons.
    size=len(support)
    if not 1<=size<=5:
        return False
    cols=[tuple(add(b,neg(a)) for a,b in zip(features(i,n),features(j,n))) for i,j in support]
    rows=list(zip(*cols))
    for basis in combinations(rows,size-1):
        v=[det([row[:k]+row[k+1:] for row in basis]) for k in range(size)]
        v=[a if k%2==0 else neg(a) for k,a in enumerate(v)]
        if len(set(map(sign,v)))!=1 or not sign(v[0]):
            continue
        for row in rows:
            total=zero
            for x,y in zip(row,v):
                total=add(total,mul(x,y))
            if total!=zero:
                break
        else:
            return True
    return False
