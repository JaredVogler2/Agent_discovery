"""Continuous-phase bounds using projected lattice rows and chord covers."""
from math import gcd,sqrt,hypot,cos,sin,floor,ceil
import csv
from window import CASES, TAUS, steps

NORMALS=[(x,y) for x in range(33) for y in range(-32,33)
         if (x>0 or y>0) and x*x+y*y<=1024 and gcd(x,y)==1]


def width(k,A,B,R):
    """Full width in row-spacing units for lens with centers ±(A,B)."""
    x,y=k
    L2=A*A+B*B
    K=hypot(x,y)
    p=abs(A*x+B*y)
    if R*p>=L2*K:
        return 2*(R*K-p)
    return 2*sqrt((R*R-L2)/L2)*abs(A*y-B*x)


def cover(intervals,K):
    """Length fraction of a union of periodic intervals."""
    split=[]
    for u,v in intervals:
        if u>=v:
            continue
        if v-u>=K:
            return 1.
        a=u%K
        b=a+(v-u)
        split.append((a,min(b,K)))
        if b>K:
            split.append((0,b-K))
    total=last=0.
    for a,b in sorted(split):
        total+=max(0,b-max(last,a))
        last=max(last,b)
    return total/K


def integrate(k,A,B,R,width0,d,N=4096):
    K=hypot(*k)
    x,y=k
    # One integer translation stepping to the next row.
    u,v=next((i,j) for i in range(-32,33) for j in range(-32,33) if i*x+j*y==1)
    shift=(x*v-y*u)/K
    a=(x*A+y*B)/K
    b=(x*B-y*A)/K
    r2=R*R-d
    if r2<=A*A+B*B:
        return 0.,0.,0.

    def chord(l,h,inner):
        start,end=-R,R
        for sign in (-1,1):
            p,q=l-sign*a,h-sign*a
            dist=max(abs(p),abs(q)) if inner else max(0.,p,-q)
            t2=r2-dist*dist
            if t2<=0:
                return 1.,0.
            t=sqrt(t2)
            start=max(start,sign*b-t)
            end=min(end,sign*b+t)
        return start,end

    # Conservative guarantee from a row with a complete period.
    low,high=0.,.5
    for _ in range(45):
        p=(low+high)/2
        l,h=chord(p/K,p/K,True)
        if h-l>=K:
            low=p
        else:
            high=p
    bounds=[0.,0.]
    for i in range(N):
        lo,hi=i/N,(i+1)/N
        rows=range(ceil(-width0/2-hi-1e-9),floor(width0/2-lo+1e-9)+1)
        for j,inner in enumerate([True,False]):
            arcs=[]
            for row in rows:
                l,h=chord((lo+row)/K,(hi+row)/K,inner)
                arcs.append((l-row*shift,h-row*shift))
            bounds[j]+=cover(arcs,K)/N
    return 2*low,*bounds


def run(case,R,t):
    label,x,y,m,g=case
    K=hypot(x,y)
    c,s=cos(t/sqrt(R)),sin(t/sqrt(R))
    n=((x*c-y*s)/K,(y*c+x*s)/K)
    orient=[(u,v) for u,v in steps(m) if u*n[0]+v*n[1]>g]
    assert len(orient)<=1
    empty=[label,R,t,0,0,*([0]*9)]
    if not orient:
        return empty
    A,B=[(R+g/2)*q-p/2 for q,p in zip(n,orient[0])]
    if A*A+B*B>=R*R:
        return empty
    w,k=min((width(k,A,B,R),k) for k in NORMALS)
    base=width((x,y),A,B,R) if label!='irrational' else ''
    blur=integrate(k,A,B,R,w,.72)
    inner=integrate(k,A,B,R,w,.5)
    outer=integrate(k,A,B,R,w,0)
    assert inner[0]<=inner[2]+1e-8 and outer[1]<=w+1e-8
    return [label,R,t,*k,base,w,inner[0],*blur[1:],*inner[1:],*outer[1:]]


if __name__=='__main__':
    with open('finite.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('case R tau kx ky original width guaranteed blur_lo blur_hi inner_lo inner_hi outer_lo outer_hi'.split())
        for case in CASES:
            for R in ([2048,32,128] if case[0]=='oblique' else [2048]):
                for t in ([0] if case[0]=='irrational' else TAUS):
                    out.writerow(run(case,R,t))
