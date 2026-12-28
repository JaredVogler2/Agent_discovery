"""Independent two-node construction and LP inversion in the width plane."""
import csv, math
from collections import defaultdict
import numpy as np
from scipy.optimize import linprog

def W(z):return -3600/math.log(z)
def width(row,joint):
    a,b,c=[float(row['m'+str(i)]) for i in range(1,4)]
    var=b-a*a
    if abs(var)<1e-13:return W(a),W(a)
    if joint:
        s=(c-a*b)/var
        p=a*s-b
        r=math.sqrt(s*s-4*p)
        lo,hi=(s-r)/2,(s+r)/2
        f=(hi-a)/r
        assert 0<=f<=1
        assert max(abs(f*lo**i+(1-f)*hi**i-m) for i,m in enumerate((a,b,c),1))<1e-9
    else:lo,hi=a,c**(1/3)
    return W(lo),W(hi)

def bounds(rows,joint):
    mat,rhs=[],[]
    for row in rows:
        t=float(row['T'])
        l,u=width(row,joint)
        mat.extend([[1,4*(t-80)],[-1,-4*(t+80)]])
        rhs.extend([l,-u])
    opt=[linprog([0,s],A_ub=mat,b_ub=rhs,method='highs') for s in (1,-1)]
    if opt[0].status==2:return None
    assert all(o.success for o in opt)
    return [o.x[1] for o in opt]

cases=defaultdict(list)
for row in csv.DictReader(open('inputs.csv')):
    cases[row['mode'],row['case']].append(row)
for mode in sorted({m for m,_ in cases}):
    n=miss=empty=0
    gains=[]
    for (m,_),rows in cases.items():
        if m!=mode: continue
        n+=1
        result=bounds(rows,True)
        if result is None:
            empty+=1
            continue
        l,u=result
        miss+=int(not l-1e-7<=float(rows[0]['alpha'])<=u+1e-7)
        if mode=='normal':
            L,U=bounds(rows,False)
            gains.append(1-(u-l)/(U-L))
    print(mode,n,empty,miss,round(float(np.median(gains)),8) if gains else '-')
