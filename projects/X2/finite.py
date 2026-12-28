"""Constructive finite witnesses in the compensated dial frame."""
from check import models
from geometry import axes,spin,rz,solar
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
import numpy as np
import csv
from collections import defaultdict
groups=defaultdict(list)
with open('finite.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow('case delta rx ry rz p q h radius_mm valid'.split())
    for case,spec,T,a,times,P in models():
        goal=np.array([[float(x[0]),float(x[1])] for x in P[:6]])
        def rays(dt):
            B=T*rz(spin*dt)
            S=[solar(spec,a,t+420+dt)[0] for t in times]
            return np.array([list(B*s) for s in S],float),min(float((axes*s)[2]) for s in S)
        base,el=rays(0)
        for dt in (600,1800):
            D,horizon=rays(dt)
            if min(el,horizon)<np.sin(np.pi/12) or min(base[:,2].min(),D[:,2].min())<.3:continue
            def residual(v):
                Q=Rotation.from_rotvec(v[:3]).apply(D)
                return (v[3:5]-v[5]*Q[:,:2]/Q[:,2:]-goal).ravel()
            v=np.array([0.,0,0,30,-20,100])
            if dt==600:
                r=residual(v).reshape(-1,2)
                v[3:5]-=(r.max(axis=0)+r.min(axis=0))/2
            else:
                v=least_squares(residual,v,x_scale='jac',max_nfev=200).x
            v=np.round(v,10)
            valid=v[5]>0 and min(Rotation.from_rotvec(v[:3]).apply(D)[:,2])>=.30
            radius=np.max(abs(residual(v)))/2
            out.writerow([case,dt,*v,round(radius,10),int(valid)])
            groups[spec[0],dt].append(radius if valid else np.inf)
for key,r in groups.items():
    z=np.array(r)
    print(*key,len(z),sum(z<=.05),sum(z<=.005),round(np.median(z),9),round(z.max(),9))
