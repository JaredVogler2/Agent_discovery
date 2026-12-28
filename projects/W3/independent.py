"""Projective distance audit using pressure determinants and Sobol cases."""
from scipy.stats import qmc
import csv,numpy as np
from math import atan,tan,asin,sin,sqrt,pi
settings={r["parameter"]:list(map(float,r["values"].split())) for r in csv.DictReader(open("design.csv"))}
h,p1,p2,delta=qmc.Sobol(4,scramble=False).random_base2(15).T
def angles(theta,r,s,d):
    z=np.exp(.5j*theta)
    a,b=z.conjugate()+r*z,z+r*z.conjugate()
    c,e=z.conjugate()+s*z,z+s*z.conjugate()
    scale=np.hypot(abs(a),abs(b))*np.hypot(abs(c),abs(e))
    worst=np.maximum(abs(a*e*d-b*c),abs(a*e-b*c*d))
    return np.arcsin(np.minimum(1,worst/scale))
worst=0
count=0
for deg in settings["theta"]:
    t=np.deg2rad(deg)
    for g in settings["gap"]:
        a=sqrt(1-g)
        beta=pi/4-atan(a)
        target=[atan(tan(t/2)*tan(beta)),asin(sin(t)*sin(beta))]
        nodes=np.exp(1j*np.r_[0,pi/2,pi-t,pi+t,t,-t])
        r=np.r_[np.sqrt(1-(1-g)*h)*np.exp(2j*pi*p1),np.exp(2j*pi*p1),nodes]
        s=a*np.r_[np.sqrt(1-h)*np.exp(2j*pi*p2),np.exp(2j*pi*p2),nodes]
        d=np.r_[np.exp(2j*pi*delta),np.ones(len(h)+len(nodes))]
        first=angles(t,r,s,d)
        second=np.maximum(first,angles(pi-t,r,s,d))
        worst=max(worst,*abs(np.array([min(first),min(second)])-target))
        count+=len(d)
assert worst<1e-10
print(count,'pressure pairs checked per design, all minima within 1e-10')
