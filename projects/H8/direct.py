"""Full images and connected components. Exact antiderivative in floating point."""
from window import CASES,steps,margins
from math import sqrt,hypot
import csv
import numpy as np
from scipy.ndimage import label


def primitive(x,y,R):
    X,Y=np.minimum(abs(x),R),np.minimum(abs(y),R)
    a=np.minimum(X,np.sqrt(R*R-Y*Y))
    def F(t):
        return (t*np.sqrt(R*R-t*t)+R*R*np.arcsin(t/R))/2
    return np.sign(x)*np.sign(y)*(a*Y+F(X)-F(a))


def area(x,y,R):
    return sum(i*j*primitive(x+.5*i,y+.5*j,R) for i in (-1,1) for j in (-1,1))


def run(labelname,x,y,m,g,R):
    n=(x/hypot(x,y),y/hypot(x,y))
    a,b=[(R+g/2)*v for v in n]
    ix,iy=np.indices((16,16))
    px,py=(ix.ravel()+.5)/16,(iy.ravel()+.5)/16
    X=np.arange(-int(R+a)-3,int(R+a)+4)[None,:,None]+px[:,None,None]
    Y=np.arange(-int(R+b)-3,int(R+b)+4)[None,None,:]+py[:,None,None]
    left,right=area(X+a,Y+b,R),area(X-a,Y-b,R)
    full=left+right
    masks=full>=.5
    mismatch=int(np.count_nonzero(masks!=((left>=.5)|(right>=.5))))
    near=np.count_nonzero(abs(full-.5)<1e-10)
    conn=np.zeros((3,3),dtype=bool)
    conn[1,1]=1
    for i,j in steps(m):
        conn[1+i,1+j]=1
    num=np.array([label(img,conn)[1] for img in masks])
    low=((X+a)**2+(Y+b)**2)
    high=((X-a)**2+(Y-b)**2)
    def merged(r2):
        return np.array([label(img,conn)[1]==1 for img in (np.minimum(low,high)<=r2)])
    inner,outer=merged(R*R-.5),merged(R*R)
    actual=num==1
    invalid=np.count_nonzero((inner&~actual)|(actual&~outer)|((num!=1)&(num!=2)))
    scores=margins(R,g,n,m,px,py)
    # Lens code skips equality at support, compare only away from ties.
    if g<max(n[0]*i+n[1]*j for i,j in steps(m))-1e-10:
        assert np.array_equal(scores>=.5,inner)
        assert np.array_equal(scores>=0,outer)
    return [labelname,m,g,R,sum(inner),sum(actual),sum(outer),mismatch,invalid,near]


if __name__=='__main__':
    with open('direct.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('case neighbors gap R inner merged point mismatch invalid near'.split())
        for case in CASES:
            for R in (2,4,8,16):
                out.writerow(run(*case,R))
        for name,x,y,*_ in CASES[:2]:
            for m in (4,8):
                for g in (1/sqrt(2),1,sqrt(2)):
                    out.writerow(run(name,x,y,m,g,4))
