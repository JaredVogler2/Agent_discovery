"""Finite-radius inner/outer lens tests for rational and irrational normals."""
from math import cos,sin,hypot,sqrt,floor
from itertools import product
import csv
import numpy as np

CASES=[('axis',1,0,4,.9),('diagonal',1,1,8,1.2),('oblique',4,3,8,1.32),
       ('irrational',1,sqrt(2),8,1.2)]
TAUS=[-2,-1.2,-.8,-.6,-.4,-.2,0,.2,.4,.6,.8,1.2,2]


def steps(k):
    return [(i,j) for i,j in product(range(-1,2),repeat=2) if 0<abs(i)+abs(j)<=k//4]


def prediction(width,K,t):
    if abs(t)<=sqrt(width):
        return min(1,K*(width+t*t))
    return min(1,2*K*abs(t)*sqrt(width))


def grid(x,y,res):
    K=hypot(x,y)
    i,j=np.indices((256*res,8*res))
    u=(i.ravel()+.5)/(256*res*K)
    v=(j.ravel()+.5)*K/(8*res)
    return (u*x-v*y)/K,(u*y+v*x)/K


def margins(R,g,n,m,px,py):
    """Max R² minus worst squared center-to-endpoint distance, clamped below at -1."""
    best=np.full(px.shape,-1.)
    for dx,dy in steps(m):
        if n[0]*dx+n[1]*dy<=g:
            continue
        a,b=[(R+g/2)*u-v/2 for u,v in zip(n,(dx,dy))]
        x,y=px+dx/2,py+dy/2
        if abs(a)<abs(b):
            x,y,a,b=y,x,b,a
        B=R*R-a*a-b*b
        if B<0:
            continue
        # For fixed Y test lattice neighbors of the minimizer
        # of X²+2|aX+bY|, clipped to [-|a|,|a|].
        extent=floor(sqrt(B))+2
        r=y-np.floor(y)
        for j in range(-extent,extent+1):
            Y=r+j
            opt=np.clip(-b*Y/a,-abs(a),abs(a))
            X=x+np.floor(opt-x)
            for u in [X,X+1]:
                np.maximum(best,B-u*u-Y*Y-2*abs(a*u+b*Y),out=best)
    return best


def main():
    with open('window.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('case R resolution tau model frozen samples blur_lower lower upper closest'.split())
        for label,x,y,m,g in CASES:
            K=hypot(x,y)
            w=max(x*i+y*j for i,j in steps(m))/K-g
            irr=label=='irrational'
            for res in [1,2]:
                px,py=grid(1,0,res) if irr else grid(x,y,res)
                for R in ([2048] if res==2 else [8,32,128,512,2048]):
                    for t in ([0] if irr else TAUS):
                        c,s=cos(t/sqrt(R)),sin(t/sqrt(R))
                        n=((x*c-y*s)/K,(y*c+x*s)/K)
                        scores=margins(R,g,n,m,px,py)
                        p=1 if irr else prediction(w,K,t)
                        frozen=1 if irr else prediction(w,K,0)
                        cuts=[.72,.5,0]
                        out.writerow([label,R,res,t,p,frozen,len(scores),
                              *[int((scores>=q).sum()) for q in cuts],
                              min(float(min(abs(scores-q))) for q in cuts)])


if __name__=='__main__':
    main()
