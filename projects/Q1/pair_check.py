"""Exact check of the disclosed shared-shift example using annual segments."""
from fractions import Fraction as F
from itertools import combinations
from connect import A,B,d,e

def merge(items):
    out=[]
    for a,b in sorted(items):
        if out and out[-1][1]>=a:
            out[-1]=(out[-1][0],max(b,out[-1][1]))
        else:out.append((a,b))
    return out

def ranges(x,m,w):
    dates=[]
    corrections=[]
    for t in range(500,12500):
        # Intersect an annual segment with the two atmospheric halfspaces.
        left,right=F(0),F(1)
        for sign in [-1,1]:
            u,v=(sign*(A[i][0]-x*d)-w*A[i][1]-20*d for i in (t,t+1))
            if min(u,v)>0: break
            if u>0:left=max(left,F(u,u-v))
            if v>0:right=min(right,F(u,u-v))
        else:
            if left>right: continue
            dates.append((t+left,t+right))
            vals=[]
            for a in [left,right]:
                b,r=[((1-a)*l+a*h)/e for l,h in zip(B[t],B[t+1])]
                vals.extend(m-b+s*(20+w*abs(r-60)) for s in [-1,1])
            corrections.append((min(vals),max(vals)))
    return merge(dates),merge(corrections)

def intersect(C,D):
    return merge((max(a,c),min(b,d)) for a,b in C for c,d in D if max(a,c)<=min(b,d))

readings=[(1040,1591),(1145,1723),(1260,1768)]
for w in [0,1]:
    rows=[ranges(x,m,w) for x,m in readings]
    dates,C=zip(*rows)
    assert all(a[-1][1]<b[0][0] for a,b in zip(dates,dates[1:]))
    print('mode',w,'span',dates[-1][-1][1]-dates[0][0][0])
    for c in C:print(c)
    print('pair widths',[max(b-a for a,b in intersect(i,j)) for i,j in combinations(C,2)])
    print('joint',intersect(intersect(C[0],C[1]),C[2]))

