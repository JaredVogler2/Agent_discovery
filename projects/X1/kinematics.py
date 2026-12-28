"""Panel vectors, direct quaternions and finite transfer around one loop."""
import math,cmath
import numpy as np


def quat(q,r):
    a,b,c,d=q
    e,f,g,h=r
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)


def apply(z,t):
    m=math.hypot(1,t)
    return (1/m,z.real*t/m,z.imag*t/m,0.)


def verify(alpha,beta,mode,y,u,v,compatible=True):
    # Starting outgoing sides of tangential central panel, then four rays in global frame.
    x=np.roll(y,1)
    assert max(abs(x+u-y-v))<1e-10
    theta=np.cumsum(alpha-180.)
    rays=np.stack([np.roll(theta,1)+180+x,theta+y,theta+beta+u,theta+beta+180-alpha+v],axis=1)
    Z=np.exp(1j*np.radians(rays))
    assert np.max(abs(np.roll(Z[:,1],1)+Z[:,0]))<1e-12
    # Recover actual corrected sectors from directions, verify local flat condition.
    angles=np.angle(np.roll(Z,-1,axis=1)/Z)
    assert np.min(angles)>0
    assert np.max(abs(angles[:,:2]+angles[:,2:]-np.pi))<1e-10
    dist=1/np.tan(angles[:,0]/2)
    lengths=dist+np.roll(dist,-1)
    closure=abs(np.sum(lengths*Z[:,1]))
    assert min(lengths)>0 and closure<1e-10
    # Independent signed multiplier from linearized vector balance, then
    # check all four finite rotations, rather than only first-order balance.
    errors=[]
    for start in (.1,-.3,1.):
        t=start
        for z,k in zip(Z,mode):
            s=1 if k=='C' else -1
            m=-(z[0]+s*z[2])/(z[1]-s*z[3])
            assert abs(m.imag)<1e-8
            m=m.real
            q=(1.,0.,0.,0.)
            for axis,fold in zip(z,(t,m*t,s*t,-s*m*t)):
                q=quat(q,apply(axis,fold))
            errors.append(math.dist(q,(1,0,0,0)))
            t*=m
        if compatible:
            errors.append(abs(t-start)/max(abs(start),1.))
        else:
            assert abs(t-start)>1e-11
    assert max(errors)<1e-9
    return closure,min(lengths),max(errors)
