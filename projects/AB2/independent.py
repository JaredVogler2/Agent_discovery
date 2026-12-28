"""Direct mixed integer formulation, no fringe enumeration."""
import csv
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

with open('design.csv') as f:
    cfg={k:list(map(float,v.split())) for k,v in list(csv.reader(f))[1:]}
S,pivot,c,rho,beta=[cfg[k][0] for k in ('S','pivot','factor','rho','beta')]
tol=2*cfg['epsilon'][0]

def solve(colors,R=0,a=rho,b=beta,zero=False):
    # Fix the higher stress at S. Variables D, S*a2, (S-D)*a1,
    # S*b2, (S-D)*b1 and all integer fringe differences.
    n=len(colors)
    rows=[]
    def add(row,lo,hi):
        rows.append((row+[0]*(5+n-len(row)),lo,hi))
    for i,l in enumerate(colors):
        g=c/l
        h=g*((pivot/l)**2-1)
        add([0,g,-g,h,-h]+[0]*i+[-1],-tol,tol)
    for sign in [-1,1]:
        add([sign+a,0,sign],-np.inf,(sign+a)*S)
        add([b,0,0,0,sign],-np.inf,b*S)
    # For fixed D, reachable scale difference u is an interval.
    # Coupling via reference clips the two endpoints symmetrically.
    if R:
        delta=tol*pivot/(c*R)
        for sign in [-1,1]:
            add([delta-sign-a,sign,-sign],-np.inf,S*delta)
    M=0 if zero else 30
    bounds=Bounds([0,S*(1-a),0,-b*S,-b*S]+[-M]*n,
                  [S,S*(1+a),S*(1+a),b*S,b*S]+[M]*n)
    A,L,U=zip(*rows)
    res=milp([-1]+[0]*(4+n),integrality=[0]*5+[1]*n,bounds=bounds,
             constraints=LinearConstraint(A,L,U),options={'mip_rel_gap':0,'presolve':False})
    assert res.success, res
    return -res.fun

with open('independent.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['triad','addition','value','max_MPa','zero_MPa'])
    for key in ('close','spread'):
        base=cfg[key]
        start,end,step=map(int,cfg['extra_range_step'])
        cases=[('base',0,{}),('known',0,dict(a=0,b=0)),('scale',0,dict(b=0)),('slope',0,dict(a=0))]
        cases += [('reference',r,dict(R=r)) for r in cfg['reference']]
        cases += [('extra',l,{}) for l in range(start,end+1,step) if l not in base]
        for typ,value,kw in cases:
            colors=base+([value] if typ=='extra' else [])
            out.writerow([key,typ,value,*[f'{solve(colors,zero=z,**kw):.10f}' for z in [False,True]]])
