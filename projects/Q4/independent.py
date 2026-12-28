"""Solve for the two lattice boundaries at fixed rotation, using elapsed time as an unknown."""
import numpy as np
from numpy.polynomial.legendre import leggauss

nodes,weights=leggauss(4)
nodes=(nodes+1)/2
weights=weights/2
step=1e-7
d=np.repeat(np.arange(21,160),2)
i=d+np.tile([-.000049,.000049],139)
omega=1.00273790935
K=1.5*.00108262668*(6378.137/(398600.4418*(86400/(2*np.pi))**2)**(1/3))**2

def edge(angle,drift,side,offset):
    c=np.cos(np.deg2rad(angle))
    h=4*c*c-1
    L=30+side*1e-5
    t=np.full(len(c),L/omega)
    n=433/t
    for _ in range(14):
        # Fixed-point update of integrated J2 term at each trial (n,t).
        z=n[:,None]+(drift*t[:,None]/30)*nodes
        J=t*K*(z**(7/3)@weights)
        t=(L-c*J)/omega
        n=(433-h*J)/t-drift*t/60
    v=(n-13.5-offset)/step
    assert min(abs(v-np.rint(v)))>1e-6
    return np.ceil(v).astype(int)

def bands(angle,B,offset):
    a,b=edge(angle,0,1,offset),edge(angle,0,-1,offset)
    u,v=edge(angle,B,1,offset),edge(angle,B,-1,offset)
    # All-pass interval and union of passing indices over the drift range.
    assert np.all((u<=a)&(a<b)&(b>=v)&(a<v))
    assert min(u)>=0 and max(b)<20000000
    return (a,v),(u,b)

def count(A,B):
    (a,b),(u,v)=A[0],B[1]
    return int(np.sum((b-a)-np.maximum(0,np.minimum(b,v)-np.maximum(a,u))))
for B in (0,1e-7,2e-6):
    before=bands(i,B,4e-9)
    for label,angle,offset in [('both',d,0),('inclination',d,4e-9),('motion',i,0)]:
        after=bands(angle,B,offset)
        print(B,label,count(before,after),count(after,before))
