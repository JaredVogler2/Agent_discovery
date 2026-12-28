"""Reproduce H4 Gaussian calculations, paired simulation and identifiability control."""
from collections import defaultdict,Counter
import csv
from fractions import Fraction
from itertools import product
from math import ceil, exp, sqrt, pi, log, erf, fsum
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr


def normal_mass(a,b,s):
    if a>0:
        return float(ndtr(-a/s)-ndtr(-b/s))
    return float(ndtr(b/s)-ndtr(a/s))


def prob(j,s,center,direct):
    if direct:
        def phi(x):
            return exp(-.5*(x/s)**2)/(s*sqrt(2*pi))
        if center:
            return quad(phi,j-.5,j+.5,epsabs=1e-15)[0]
        def density(x):
            return phi(x)*(1-abs(x-j))
        return sum(quad(density,i,i+1,epsabs=1e-15)[0] for i in (j-1,j))
    if center:
        return normal_mass(j-.5,j+.5,s)
    def first(a,b):
        return s*(exp(-.5*(a/s)**2)-exp(-.5*(b/s)**2))/sqrt(2*pi)
    return ((1-j)*normal_mass(j-1,j,s)+first(j-1,j)
            +(1+j)*normal_mass(j,j+1,s)-first(j,j+1))


def law(s,center,direct):
    m=ceil(12*s)+2
    p={j:prob(abs(j),s,center,direct) for j in range(-m,m+1)}
    assert min(p.values())>=-1e-14 and abs(fsum(p.values())-1)<1e-12
    return p


def metrics(s,k,h,model):
    err=.125 if model=='frame-error' else 0
    short=law(sqrt(s*s+err),model=='center',False)
    long=law(sqrt(s*s*k**(4*h)+err),model=='center',True)
    proxy=defaultdict(float)
    for j,p in long.items():
        b,r=divmod(j,k)
        proxy[b]+=p*(k-r)/k
        proxy[b+1]+=p*r/k
    tv=.5*fsum(abs(proxy.get(i,0)-short.get(i,0)) for i in short.keys()|proxy.keys())
    m1=fsum(i*i*p for i,p in short.items())
    m2=fsum(i*i*p for i,p in long.items())
    corr=fsum((j%k)*(k-j%k)*p for j,p in long.items())
    raw=k*k*m1-m2
    return [model,s,k,h,tv,raw-corr,short[0]-proxy[0],raw,raw-(k*k-1)/6,m1/2,m2/(2*k*k)]


def simulate(pop):
    n=200_000
    half=sqrt(2*log(12/.01)/n)
    rng=np.random.Generator(np.random.PCG64(20261228))
    detected=set()
    with open('pairs.csv','w',newline='') as f,open('simulation.csv','w',newline='') as g:
        pair=csv.writer(f,lineterminator='\n')
        pair.writerow(['sigma','H','short','long','tracks'])
        out=csv.writer(g,lineterminator='\n')
        out.writerow(['sigma','H','F_hat','lower','upper','population_F'])
        for s,h in product((.25,1.),(.25,.5,.75)):
            x,y=rng.standard_normal((2,n))
            u=rng.random(n)
            slope=(1+4**(2*h)-3**(2*h))/2
            a=np.floor(u+s*x).astype(int)
            b=np.floor(u+s*(slope*x+sqrt(4**(2*h)-slope*slope)*y)).astype(int)
            counts=Counter(zip(a.tolist(),b.tolist()))
            for (i,j),t in sorted(counts.items()):
                pair.writerow([s,h,i,j,t])
            fhat=float(np.mean((a==0)-np.maximum(0.,1-abs(b)/2)))
            target=pop[s,2,h]
            out.writerow([s,h,fhat,fhat-half,fhat+half,target])
            assert abs(fhat-target)<=half
            if h==.5:
                assert abs(fhat)<=half
            elif abs(fhat)>half and fhat*(h-.5)>0:
                detected.add(h)
    assert detected=={.25,.75}


def alias():
    tables=[]
    for alt in (False,True):
        freq=Counter()
        x2=y2=0
        for sign,b,u in product((-1,1),(0,1),range(4)):
            x=sign*(2*b if alt else 1)
            y=sign*2
            freq[(u+x)//4,(u+y)//4]+=1
            x2+=x*x
            y2+=y*y
        tables.append(freq)
        print('alias control',alt,sorted(freq.items()),'out of 16, MSD ratio',Fraction(y2,x2))
    assert tables[0]==tables[1]


def main():
    rows=[metrics(s,k,h,'uniform') for s,k,h in
          product((1/16,.25,1.,4.),(2,3,4),(.25,.5,.75))]
    null=[r for r in rows if r[3]==.5]
    for idx in range(4,9):
        mx=max(abs(r[idx]) for r in null)
        print('null max absolute',('TV','D','F','raw','uniform_error')[idx-4],mx)
        assert mx<=1e-8 if idx<=6 else mx>1e-3
    assert all(r[5]*(r[3]-.5)<0 and r[6]*(r[3]-.5)>0 for r in rows if r[3]!=.5)
    for model in ('center','frame-error'):
        extra=[metrics(s,2,.5,model) for s in (.25,1.)]
        rows+=extra
        assert max(r[4] for r in extra)>1e-3
    with open('population.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('phase sigma k H TV D F raw uniform_error apparent_short apparent_long'.split())
        writer.writerows(rows)
    simulate({(r[1],r[2],r[3]):r[6] for r in rows if r[0]=='uniform'})
    alias()


if __name__=='__main__':
    main()
