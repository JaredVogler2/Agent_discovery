"""Recover an eccentric-orbit clock by monotonicity of one paired-line invariant."""
import csv
from geometry import mp,orbit,deg,eps,longitude
from clock import cross
from check import models


def invariant(P,j):
    lines=[cross(P[i],P[i+1]) for i in (0,2,4)]
    r=max(range(3),key=lambda k:abs(lines[j][k]))
    U,V=[cross(lines[j],lines[k]) for k in range(3) if k!=j]
    X,Y=P[2*j:2*j+2]
    A=cross(U,X)[r]*cross(V,Y)[r]
    B=cross(U,Y)[r]*cross(V,X)[r]
    return (A+B)/(A-B)


def solve(spec,times,P):
    model,L,M,phi,_=spec
    phases=[phi*deg,0,-phi*deg]
    targets=[]
    angles=[]
    for j in (1,2):
        u,v=[mp.pi/2+mp.atan(mp.cos(eps)*mp.tan((k-phases[j])/2))
             for k in phases if k!=phases[j]]
        angles.append((u,v))
        targets.append(invariant(P,j)*mp.sin(u-v))

    def evaluate(i,tau):
        u,v=angles[i]
        X,xp=longitude(L*deg,times[2+2*i]+tau,model)
        Y,yp=longitude(L*deg,times[3+2*i]+tau,model)
        D=Y-X
        S=X+Y-u-v
        Q=(mp.cos(S)-mp.cos(D)*mp.cos(u-v))/mp.sin(D)
        derivative=(-(xp+yp)*mp.sin(S)+(yp-xp)*(mp.cos(u-v)-mp.cos(S)*mp.cos(D))/mp.sin(D))/orbit
        return abs(mp.sin(S)),Q-targets[i],derivative

    i=max(range(2),key=lambda j:evaluate(j,0)[0])
    D=[evaluate(i,t)[2] for t in range(-3600,3601,300)]
    lo,hi=mp.mpf(-3600),mp.mpf(3600)
    sign=mp.sign(evaluate(i,lo)[1])
    assert sign!=mp.sign(evaluate(i,hi)[1])
    for _ in range(64):
        m=(lo+hi)/2
        if mp.sign(evaluate(i,m)[1])==sign:
            lo=m
        else:
            hi=m
    t=(lo+hi)/2
    return i+1,float(abs(t-420)),float(min(d*mp.sign(D[0]) for d in D)),float(max(abs(evaluate(j,t)[1]) for j in (0,1)))


with open('geometry.csv') as f:
    keep={int(r['case']) for r in csv.DictReader(f) if r['eligible']=='1' and r['model']=='ellipse'}
with open('eccentric.csv','w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('case line error min_scaled_slope residual'.split())
    data=[]
    for case,spec,T,a,times,P in models():
        if case in keep:
            res=solve(spec,times,P)
            data.append(res)
            out.writerow([case,*res])
print(len(data),'center selected',sum(r[0]==1 for r in data),'max_clock_error',max(r[1] for r in data),
      'minimum_scaled_slope',min(r[2] for r in data),'max_residual',max(r[3] for r in data))
