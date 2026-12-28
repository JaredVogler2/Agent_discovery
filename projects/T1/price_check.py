"""Find feasible station prices by a three-state path optimization."""
import numpy as np
from itertools import groupby
from fractions import Fraction
D=10**6
x=np.loadtxt('net.csv',delimiter=',',skiprows=1,dtype=np.int64)
p=np.loadtxt('prices.csv',delimiter=',',skiprows=1,dtype=np.int64)
states=np.array([-D,0,D])
for (scale,H),group in groupby(p,key=lambda r:tuple(r[:2])):
    rows=np.array(list(group))
    assert np.array_equal(rows[:,2],np.arange(720))
    cap=(x[:,1]*scale+99)//100
    diff=cap[:,None,None]*np.maximum(0,states[:,None]-states[None,:])
    best=-cap[:,None]*np.maximum(0,-states)
    truck=0
    cost=0
    for _,_,t,mu,h in rows:
        assert abs(mu)<=min(D,h)
        cost+=H*h+20*max(0,truck-mu)
        truck=mu
        best=(best[:,:,None]-diff).max(axis=1)+x[:,2+t,None]*states
        best[:,abs(states-mu)>h]=-10**15
    cost+=20*max(0,truck)
    profit=(best-cap[:,None]*np.maximum(0,states)).max(axis=1).sum()
    print(scale,H,Fraction(int(profit-cost),D))
