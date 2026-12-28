"""Rational separation checks and direct antiderivative examples."""
from fractions import Fraction as Q
from itertools import combinations
from cmath import exp
from math import sin,pi,tau
from collections import Counter

def wrap(z):
    return abs(z-round(z))
rho=Q(2001,2)
alpha=Q(4,5)
dx=Q(1,100000)
bounds=Counter()
slacks={}
for n,m in combinations(range(-4,5),2):
    k=m-n
    if k%5:
        test='exposure'
        # Max total signed-frequency magnitude below 9.
        margin=wrap(alpha*k)-2*alpha*dx-9*Q(1,1000)-2*Q(2,100)
        assert wrap(alpha*k)>=Q(1,5)
    else:
        test='time'
        assert n<0<=m and k==5
        assert wrap(k*rho)==Q(1,2)==Q(1,10)*k
        margin=wrap(k*rho)-2*rho*dx-(k+2*dx)*Q(6,100)-2*Q(25,1000)
    assert margin>0
    bounds[test]+=1
    slacks[test]=min(margin,slacks.get(test,1))
for k in bounds:
    print(k,bounds[k],'minimum rational margin',slacks[k],'cycles',float(slacks[k]))
for d in [1-Q(20,10**6),1+Q(20,10**6)]:
    for t in [rho-Q(3,100),rho+Q(3,100)]:
        assert abs(t/d-rho)<Q(6,100)

def average(y,w,t):
    return (exp(1j*tau*y*(t+w))-exp(1j*tau*y*t))/(1j*tau*y*w)
def trace(y,r,alpha,a,b,g):
    assert max(1,g)*(abs(a)+abs(b))<.5
    return [.5+gain*(a*average(y,width,start+i)+b*average(2*y,width,start+i)).real
            for gain,start,width in [(1.,0.,1.),(g,r,alpha)] for i in range(256)]
def pair(label,first,second,gap,alpha,harm=True,second_gap=None,second_gain=1):
    a=.02+.01j
    b=(.005-.004j) if harm else 0
    left=trace(first,gap,alpha,a,b,1)
    scale=second/first
    right=trace(second,second_gap or gap,alpha,scale*a,scale*b,second_gain)
    assert max(abs(x-y) for x,y in zip(left,right))<1e-10
    print(label,'collision verified to 1e-10 across',len(left),'row values')
pair('clock boundary',-.7,4.3,1000.4,.8)
pair('integer frame gap',-.7,4.3,1000.,.8)
pair('integer shutters and gap',.3,1.3,1000.,2.)
pair('no second harmonic',2.3,4.3,1000.5,.8,False,1000.5+.2/4.3,sin(pi*.84)/sin(pi*.44))
