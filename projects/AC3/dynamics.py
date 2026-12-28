"""Collocation in phase for AC3. Work with hull plus relative COM velocity."""
import csv
import numpy as np
from numpy.polynomial import Polynomial

with open('design.csv') as f:
    design = {k:list(map(float,v.split())) for k,v in list(csv.reader(f))[1:]}
M,mu,K,U=(design[k][0] for k in ('M','mu','K','U'))

def quadrature(degree):
    nodes,weights=np.polynomial.legendre.leggauss(degree)
    nodes=(1+nodes)/2
    weights=weights/2
    c=[]
    for i,w in enumerate(nodes):
        basis=Polynomial.fromroots(np.delete(nodes,i))
        c.append(basis.integ()(nodes)/basis(w))
    return nodes,weights,np.asarray(c)

def inputs(a,d,X,B,h):
    t=a%1
    drive=t<d
    dur=np.where(drive,d,1-d)
    b=np.where(drive,t,t-d)/dur
    f=np.where(drive,(1-np.cos(2*np.pi*b))*(1+h*(2*b-1))/d,0)
    omega=np.pi/(B*dur)
    sign=np.where(drive,1,-1)
    return (f,sign*X/2*omega*np.sin(np.pi*b),sign*X/2*omega**2*np.cos(np.pi*b))

def calc(spm,d,X,h,offsets,n=100,degree=4):
    B=60/spm
    assert np.allclose(n*offsets,np.rint(n*offsets)) and abs(n*d-round(n*d))<1e-10
    nodes,weights,mat=quadrature(degree)
    a=(np.arange(n)[:,None]+nodes)/n
    def average(y):
        return np.sum(y*weights,axis=(-2,-1))/n
    def centered(y):
        return y-average(y)[:,None,None]
    def primitive(y):
        ends=(y*weights).sum(axis=-1)
        prior=np.cumsum(ends,axis=1)-ends
        return centered((prior[:,:,None]+y@mat)/n)
    f,xd,xdd=[(z1[None,:,:]+z2)/2 for z1,z2 in zip(inputs(a,d,X,B,h),
                             inputs(a[None,:,:]-offsets[:,None,None],d,X,B,h))]
    assert np.max(np.abs(average(f)-1))<1e-11 and np.max(np.abs(average(xd)))<1e-11
    v=U-mu*xd
    for steps in range(80):
        scale=average(v**2)
        net=K/M*(scale[:,None,None]*f-v**2)
        nxt=U-mu*xd+B*primitive(net)
        if np.max(abs(nxt-v))<2e-13:
            break
        v=nxt
    else:
        raise RuntimeError('periodic iteration failed')
    assert v.min()>0 and np.max(abs(average(v)-U))<1e-11
    data=np.column_stack((offsets,average((v-U)**2)/U**2,average(v**3)/U**3,
                         average((net-mu*xdd)**2),scale*K,
                         v.min(axis=(1,2)),v.max(axis=(1,2))))
    return data
