"""Dual optimization for up to three observed points."""
import numpy as np
from math import ceil,pi

class Arc:
    def __init__(self,shape,start,end,N):
        a,b=shape.theta[start],shape.theta[end]
        m=ceil(N*(b-a)/(2*pi))
        step=(b-a)/m
        z,nd=shape.curve(a+step*(np.arange(m)+.5))
        order=np.argsort(z.imag)
        self.y=z.imag[order]
        self.weights=np.abs(nd[order])*step
        self.cdf=self.weights.cumsum()
        self.length=self.cdf[-1]
        self.med=self.y[self.cdf.searchsorted(self.length/2)]
    def derivative(self,x):
        k=self.y.searchsorted(x,side='right')
        return (2*self.cdf[k-1] if k else 0)-self.length
    def cost(self,x):
        return float(np.sum(self.weights*abs(self.y-x)))

def dual(arcs,e):
    med=[a.med for a in arcs]
    if e==0:return sum(a.cost(x) for a,x in zip(arcs,med))
    def root(sign):
        l,h=min(med),max(med)
        for _ in range(52):
            x=(l+h)/2
            if (sum(max(0,sign*a.derivative(x)) for a in arcs)-2*e)*sign<0:l=x
            else:h=x
        return h
    lower=root(1)
    upper=root(-1)
    if lower>upper:
        l,h=min(med),max(med)
        for _ in range(52):
            x=(l+h)/2
            if sum(a.derivative(x) for a in arcs)<0:l=x
            else:h=x
        return sum(a.cost(h) for a in arcs)
    cuts=[max(lower,min(upper,t)) for t in med]
    return sum(a.cost(x) for a,x in zip(arcs,cuts))+2*e*(max(cuts)-min(cuts))

def costs(shape,N,evalues,dirs):
    cache={}
    for d in dirs:
        nodes=sorted([0,180,360]+([d] if d else []))
        segments=[]
        for i,j in zip(nodes,nodes[1:]):
            if (i,j) not in cache:cache[i,j]=Arc(shape,i,j,N)
            segments.append(cache[i,j])
        yield d,[dual(segments,e) for e in evalues]
