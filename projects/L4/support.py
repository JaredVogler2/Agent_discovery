"""Optimize projections of weighted bearings given the full prevailing sector."""
from itertools import accumulate
from math import cos,radians

def scores(angle,k,free):
    """Sector suprema for a normal pointing at angle. Speeds fixed or bounded."""
    values=[]
    for j in range(k):
        delta=abs((angle-360*j/k+180)%360-180)
        a=cos(radians(max(0,delta-180/k)))
        values.append(max(0,a) if free else a)
    return values

class Projection:
    def __init__(self,counts,winner,weights,values):
        self.c,self.m,self.n=counts,winner,len(weights)
        k=len(counts)
        self.prefix=list(accumulate(sorted(weights,reverse=True),initial=0))
        self.order=sorted(range(k),key=values.__getitem__,reverse=True)
        self.values=values
        # q >= existing count + tie offset. Sum of all available slots
        # k*q - sum(counts) - winner must cover the hidden observations.
        self.low=max(max(a+(i<winner) for i,a in enumerate(counts)),
                     (self.n+sum(counts)+winner+k-1)//k)
        self.high=counts[winner]+self.n

    def at(self,q):
        if not self.low<=q<=self.high:
            raise ValueError('infeasible')
        forced=q-self.c[self.m]
        free=self.n-forced
        used=value=0
        for j in self.order:
            if j==self.m:
                n=forced
            else:
                n=min(free,q-(j<self.m)-self.c[j])
                free-=n
            value+=self.values[j]*(self.prefix[used+n]-self.prefix[used])
            used+=n
        assert used==self.n
        return value

    def maximum(self):
        lo,hi=self.low,self.high
        if lo>hi:
            raise ValueError('winner impossible')
        while lo<hi:
            mid=(lo+hi)//2
            if self.at(mid)<self.at(mid+1):
                lo=mid+1
            else:
                hi=mid
        return self.at(lo)

def oracle(counts,weights,values):
    """All hidden sector counts known."""
    slots=sorted([x for x,n in zip(values,counts) for _ in range(n)],reverse=True)
    return sum(x*y for x,y in zip(slots,sorted(weights,reverse=True),strict=True))
