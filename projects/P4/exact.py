"""Unrestricted affine-clock solution and certificate checks."""
from design import pairs, schedule, Q
from math import factorial
import csv

def weights(m,t):
    path=t[2:m+1]
    spokes=t[m+1:-2]
    a=Q(t[1]-path[0],t[0]-t[1])
    w=[Q(1)]
    for i,d in enumerate(spokes):
        w.append(w[-1]*Q(path[i]-d,path[i+1]-d))
    b=w[-1]*Q(path[-1]-t[-1],t[-2]-t[-1])
    return [a,-1-a]+w+[x-y for x,y in zip(w,w[1:])]+[b,w[-1]-b]

def verify(m,t):
    e=pairs(m)
    w=weights(m,t)
    assert len(w)==len(e)==len(t) and all(w)
    for degree in (0,1):
        c=[0]*(m+1)
        for (i,j),d,u in zip(e,t,w):
            c[i]+=d**degree*u
            c[j]-=d**degree*u
        assert not any(c)
    L=abs(w[0])/sum(map(abs,w))
    goal=[int(k==0)-(L if u*w[0]>0 else -L) for k,u in enumerate(w)]
    clocks=[(0,0)]
    def val(i,d):
        a,b=clocks[i]
        return a+d*b
    def fit(s,y,d,z):
        slope=(y-z)/(s-d)
        clocks.append((y-s*slope,slope))
    fit(t[0],goal[0],t[1],goal[1])
    for i in range(2,m+1):
        h=m+i-1
        fit(t[i],val(i-1,t[i])-goal[i],t[h],goal[h])
    assert all(val(i,d)-val(j,d)==g for (i,j),d,g in zip(e,t,goal))
    assert max(abs(Q(i==1,2)-int(k==0)) for k,(i,j) in enumerate(e))==Q(1,2)
    return L,max(abs(b) for a,b in clocks)

if __name__=='__main__':
    with open('analytic.csv','w') as f:
        writer=csv.writer(f)
        writer.writerow(['m','schedule','L','unit_max_slope'])
        for m in [*range(2,33),64,128]:
            for k in 'FRZ':
                t=schedule(m,k)
                L,b=verify(m,t)
                assert verify(m,[2*m+2-d for d in t])==(L,b)
                D=5*3**(m-1)-1
                if k=='F': assert L==Q(1,D)
                if k=='R': assert L==Q(2*3**(m-1),D)
                if k=='Z': assert L<=Q(1,factorial(m-2))
                writer.writerow([m,k,L,b])
