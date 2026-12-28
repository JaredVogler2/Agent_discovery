"""Independent shooting for the registered 153 staggered schedules."""
import numpy as np
import csv

q=np.tile(np.arange(51),3)
h=np.repeat([-.8,0.,.8],51)
M,K,U,B,mu,X,d=180.,4.,4.,2.,5/6,.60,.40

def solve(N):
    assert N%100==0
    dt=B/N
    index=(np.arange(N)[:,None]+q[None,:]*(N//100))%N
    def forces(j):
        drive=index<round(N*d)
        a=(index+j)/N
        u=np.where(drive,a/d,(a-d)/(1-d))
        f=drive*(1-np.cos(2*np.pi*u))*(1+h*(2*u-1))/d
        acc=.5*X*np.cos(np.pi*u)*(np.pi/B)**2*np.where(drive,1/d**2,-1/(1-d)**2)
        return (f+np.repeat(f[:,::51],51,axis=1))/2,-mu*(acc+acc[:,0:1])/2
    stages=[forces(j) for j in (0,.5,1)]
    z=np.full((2,len(q)),1.)
    z[0]*=U
    z[1]*=K*U**2/M
    for iteration in range(9):
        y=np.zeros((8,len(q)))
        y[0]=z[0]
        y[1]=1
        def rhs(t,state):
            v,r,s=state[:3]
            f,g=stages[t]
            a=-2*K/M*v
            return np.array([f[i]*z[1]+g[i]+.5*a*v,a*r,a*s+f[i],v,r,s,v**2,v**3])

        for i in range(N):
            k=rhs(0,y)
            m=rhs(1,y+.5*dt*k)
            n=rhs(1,y+.5*dt*m)
            p=rhs(2,y+dt*n)
            y+=dt/6*(k+2*m+2*n+p)
        v,r,s,I,R,S,J,H=y
        err,end=I-U*B,v-z[0]
        if max(abs(err).max(),abs(end).max())<1.e-11:
            return J/(B*U**2)-1,H/(B*U**3)
        det=(r-1)*S-s*R
        z[0]-=(S*end-s*err)/det
        z[1]-=((r-1)*err-R*end)/det
    raise RuntimeError('Shooting did not converge')

coarse=np.array(solve(200))
fine=np.array(solve(800))
assert abs(coarse-fine).max()<1.e-7
with open('independent.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['h','q','V_over_U2','P_over_KU3'])
    for a,b,v,p in zip(h,q/100,*fine):
        out.writerow([a,b,f'{v:.11f}',f'{p:.11f}'])
