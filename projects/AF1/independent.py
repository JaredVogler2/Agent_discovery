"""Check the nominal panel by boundary primal LP and harmonic extension."""
import csv
import numpy as np
from scipy.optimize import brentq,linprog
from scipy.sparse import eye,vstack

N=2048
I=eye(N,format='csr')
D=I-I[np.roll(np.arange(N),-1)]
C=vstack([D,-D],format='csc')
e=.02
grid=2*np.pi*np.arange(512)/512
modes=np.fft.fftfreq(len(grid),1/len(grid))

def study(n,c):
    a=1/np.sqrt(1+n*abs(c)**2)
    def geometry(t):
        z=np.exp(1j*t)
        return a*(z+c*z**n),a*(z+n*c*z**n)
    def param(deg):
        x=np.deg2rad(deg)
        return brentq(lambda t:t-x+np.angle(1+n*c*np.exp(1j*(n-1)*t)),x-1,x+1)
    angles=np.array([param(i*15) for i in range(24)])
    w,r=geometry(grid)
    # h = harmonic extension of B minus B for Delta B = forcing.
    B=np.array([abs(w)**2/4,w.real**3/6,w.imag**3/6])
    coeff=np.fft.fft(B,axis=1)*abs(modes)/len(grid)
    def design(t):
        w,r=geometry(t)
        dr=np.array([(w.conj()*r).real/2,w.real**2*r.real/2,w.imag**2*r.imag/2])
        b=(dr-(coeff@np.exp(1j*np.outer(modes,t))).real)/abs(r)
        return (b*b[0]).T
    force=design(grid).T@r.real*(2*np.pi/len(grid))
    assert max(abs(force[0]),abs(force[2]))<1.e-10 and force[1]>0
    mats=design(angles)
    for j in range(24):
        if j in (0,12):continue
        ix=[0,12,j]
        weights=np.linalg.solve(mats[ix].T,np.array([0,force[1],0]))
        equilibrium=e*sum(abs(weights))
        cuts=np.sort(angles[ix])
        length=np.diff(np.r_[cuts,cuts[0]+2*np.pi])
        count=np.rint(N*length/(2*np.pi)).astype(int)
        count[-1]+=N-sum(count)
        t=np.concatenate([start+dt*np.arange(num)/num for start,dt,num in zip(cuts,length,count)])
        u=geometry(t)[0]
        ds=abs(np.roll(u,-1)-u)
        dy=(np.roll(u.imag,-1)-np.roll(u.imag,1))/2
        bounds=np.full((N,2),[-np.inf,np.inf])
        bounds[np.r_[0,np.cumsum(count)[:-1]]]=[-e,e]
        lp=linprog(-dy,C,np.r_[ds,ds],bounds=bounds,method='highs-ds')
        assert lp.success
        yield j*15,-lp.fun,equilibrium,force[1]

with open('independent.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['id','degree','boundary','equilibrium','volume'])
    for row in csv.DictReader(open('shapes.csv')):
        n=int(row['n'])
        c=float(row['n2abs'])/n**2*np.exp(1j*np.deg2rad(float(row['phase_deg'])))
        for angle,*result in study(n,c):
            out.writerow([row['id'],angle,*[f'{x:.10f}' for x in result]])
        f.flush()
