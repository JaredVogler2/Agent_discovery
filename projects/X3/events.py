"""Abstract two-clock events and boundary checks."""
from design import families
from collections import Counter
from math import exp,expm1,log1p,cos,pi,sqrt
import csv

def G(s,z,cap):
    if cap and z>1:
        return expm1(s)/s+exp(s)*(z-1)
    return expm1(s*z)/s

def boundary(k,d,s,t,cap,D):
    def diff(z):
        return G(s,z,cap)-G(t,z,cap)
    a,b=0,1
    while diff(b)<d/D:b*=2
    for _ in range(75):
        m=(a+b)/2
        if diff(m)<d/D:a=m
        else:b=m
    z=(a+b)/2
    return k-D*G(t,z,cap),z

def event(K,s,cap,D,h):
    if K<=h:return K
    v=(K-h)/D
    if cap and v>expm1(s)/s:
        z=1+(v-expm1(s)/s)/exp(s)
    else:
        z=log1p(s*v)/s
    assert abs(h+D*G(s,z,cap)-K)<1e-12
    return h+D*z

def sign(v):
    if abs(v)<=1e-12:return 0
    return 1 if v>0 else -1

def audit():
    totals=Counter()
    residual=[]
    with open('checks.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('K2 delta S1 S2 cap D boundary z negative ties positive'.split())
        for b,c,(s,t),cap in families():
            k,d,s,t=b/2,c/4,s/2,t/2
            values=[]
            for j in range(1,65):
                D=j/8
                H,z=boundary(k,d,s,t,cap,D)
                values.append(H)
                if H>=0:
                    residual.append(abs(event(k+d,s,cap,D,H)-event(k,t,cap,D,H)))
                count=Counter()
                for i in range(25):
                    h=i/8
                    e1=event(k+d,s,cap,D,h)
                    e2=event(k,t,cap,D,h)
                    pred=sign(h-H)
                    for delay in (0,7):
                        assert pred==sign((e1+delay)-(e2+delay)),(k,d,s,t,cap,D,h,H,e1,e2)
                    count[pred]+=1
                out.writerow([k,d,s,t,cap,D,H,z,count[-1],count[0],count[1]])
                totals.update(count)
            assert all(x>y for x,y in zip(values,values[1:]))
            assert all(a-2*b+c>=-1e-12 for a,b,c in zip(values,values[1:],values[2:]))
    print('event pairs',sum(totals.values()),sorted(totals.items()),'shift checks',2*sum(totals.values()))
    print('feasible ties checked',len(residual),'max discrepancy',max(residual))

if __name__=='__main__':audit()
