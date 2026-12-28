"""Conformal disk map and normal derivative basis for three Poisson problems."""
import csv,math
import numpy as np
from scipy.optimize import brentq
from itertools import combinations

angles=[d for d in range(0,360,15) if d not in (0,180)]
def shapes():
    with open('shapes.csv') as f:
        for r in csv.DictReader(f):
            n=int(r['n'])
            yield int(r['id']),Geometry(n,float(r['n2abs'])/n**2*np.exp(1j*np.deg2rad(float(r['phase_deg']))))

class Geometry:
    def __init__(self,n,c):
        self.n,self.c=n,c
        d=abs(c)**2
        self.a=a=(1+n*d)**-.5
        self.theta={angle:self.normal(angle) for angle in range(0,361,15)}
        assert np.all(np.diff(list(self.theta.values()))>0)
        # Response on disk from f'(z) conjugate(f'(z)), then from its product with f(z).
        self.forms=[]
        for forcing in ({0:1},{1:a,n:a*c}):
            coeff={}
            for i,x in [(0,a),(n-1,n*a*c)]:
                for j,y in [(0,a),(n-1,n*a*c.conjugate())]:
                    for m,w in forcing.items():
                        index=i+m-j
                        coeff[index]=coeff.get(index,0)+x*y*w/(2*(max(i+m,j)+1))
            self.forms.append(coeff)
        # Integrated volume of unit-pressure solution by t=r² and angular averaging.
        u,w=np.polynomial.legendre.leggauss(16)
        t=(1+u)/2
        self.volume=np.pi*a**4/8*np.dot(w,(1-t+d*(1-t**n))*(1+n*n*d*t**(n-1))+2*n*d*t**(n-1)*(1-t))

    def curve(self,t):
        z=np.exp(1j*t)
        return self.a*(z+self.c*z**self.n), self.a*(z+self.n*self.c*z**self.n) # point, normal times speed

    def normal(self,d):
        target=np.deg2rad(d)
        return brentq(lambda t:t+np.angle(1+self.n*self.c*np.exp(1j*(self.n-1)*t))-target,
                      target-np.pi/2,target+np.pi/2,xtol=1e-14)

    def basis(self,t,derivative=False):
        _,normal=self.curve(t)
        n=self.n
        speed=np.abs(normal)
        p,h=[sum(c*np.exp(1j*k*t) for k,c in d.items()) for d in self.forms]
        mat=np.stack([p.real**2,p.real*h.real,p.real*h.imag],axis=-1)/speed[...,None]**2
        if not derivative:return mat
        dp,dh=[sum(1j*k*c*np.exp(1j*k*t) for k,c in d.items()) for d in self.forms]
        Jprime=2*self.a**2*n*(1-n)*np.imag(self.c*np.exp(1j*(n-1)*t))
        prod=np.stack([2*dp.real*p.real,(dp.real*h+p.real*dh).real,(dp.real*h+p.real*dh).imag],axis=-1)
        return (prod-mat*Jprime[...,None])/speed[...,None]**3

    def identities(self,N=16384):
        t=2*np.pi*np.arange(N)/N
        point,normal=self.curve(t)
        area=np.pi*np.mean((point*normal.conjugate()).real)
        force=2*np.pi*np.mean(normal.real[:,None]*self.basis(t),axis=0)
        err=np.array([area-np.pi,*force])-np.array([0,0,self.volume,0])
        assert max(abs(err))<1e-8
        return err

def recover(M,volume,fixed=None):
    # Dual l1 optimum supported on linearly independent rows of M.
    cols=[j for j in range(3) if j!=fixed]
    target=np.array([0.,volume,0.])[cols]
    M=M[:,cols]
    best=np.inf
    for i in range(1,min(M.shape)+1):
        for rows in combinations(range(len(M)),i):
            A=M[list(rows)].T
            x=np.linalg.lstsq(A,target,rcond=1e-12)[0]
            if np.max(abs(A@x-target))<1e-10:best=min(best,sum(abs(x)))
    return best
