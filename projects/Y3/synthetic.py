"""Deterministic normalized phases and center distances."""
import csv
import numpy as np
h=.0025
P=.2
g0=9.81
delta=h/P
scale=g0*P**2/2

def design(N):
    x=np.arange(N+1)/80
    z=x+delta
    H=scale*(z**2+delta**2/6)
    c,s=np.cos(2*np.pi*x),np.sin(2*np.pi*x)
    A=np.array([np.ones_like(x),c,s,x*c,x*s])
    return x,H,A

if __name__=='__main__':
    with open('grid.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['j','x','t','H','cos','sin','xcos','xsin'])
        x,H,A=design(120)
        for j in range(121):
            w.writerow([j,x[j],(j+1)*h,H[j],*A[1:,j]])
