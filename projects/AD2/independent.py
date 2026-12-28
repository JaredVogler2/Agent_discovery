"""Gauss-Legendre product rule on each band with numerical root search."""
import numpy as np
from scipy.optimize import root
from scipy.special import roots_legendre
import csv

with open('design.csv') as f:
    params={k:list(map(float,v.split())) for k,v in list(csv.reader(f))[1:]}
H=params['H'][0]
W=params['W'][0]

def calculate(s,start,n):
    u,w=roots_legendre(n)
    x2=(W*u/2)**2
    def integrate(cuts,d,e=0,view='meter'):
        edges=np.r_[0,cuts,H]
        half=np.diff(edges)/2
        z=edges[:-1,None]+half[:,None]*(u+1)-e
        t=d*d+z[:,:,None]**2+x2
        if view=='omega':
            k=d*t**(-1.5)
        elif view=='eye':
            k=d*d/t**2
        else:
            k=d*z[:,:,None]/t**2
        parts=half*((k@w)@w)*W/2
        return (parts[::2].sum()-parts[1::2].sum())/parts.sum()
    def equations(cuts):
        return np.array([integrate(cuts,d*s) for d in (1,2,4)])
    sol=root(equations,start,tol=1e-11)
    assert np.all(np.diff(np.r_[0,sol.x,H])>0) and max(abs(equations(sol.x)))<1e-10
    return np.r_[sol.x,[integrate(sol.x,.5,e,v) for e in params['eye_e'] for v in ['eye','omega']]]

with open('independent.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['s','z1','z2','z3','V30','O30','V65','O65'])
    start=np.array([.2,.6,1.2])
    for s in params['s']:
        a=calculate(s,start,48)
        b=calculate(s,a[:3],80)
        assert max(abs(a-b))<1e-9
        out.writerow([s,*[f'{v:.11f}' for v in b]])
        start=b[:3]
