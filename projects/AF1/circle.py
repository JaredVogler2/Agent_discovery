"""Continuous circle design and direct quadrature comparison."""
from geometry import Geometry,angles
from boundary import dual,Arc
from compute import errors,save
from scipy.optimize import brentq
from math import sin,cos,asin,pi,degrees,radians

def optimum(e):
    return brentq(lambda t:2*sin(t)-sin(t/2)-sin((pi+t-2*e)/4),0,(pi-2*e)/3)

def absolute(i,j,c):
    z=asin(c)
    nodes=[i,*[k for k in (z,pi-z) if i<k<j],j]
    return sum(abs(cos(a)-cos(b)-(b-a)*c) for a,b in zip(nodes,nodes[1:]))

def analytic(t,e):
    t=min(t%pi,pi-t%pi)
    end=pi/2-e
    lower=sin(end/2)
    if t>=end or t==0:
        return 2*absolute(0,pi,lower)+4*e*lower
    a=sin(t/2)
    b=sin((pi+t-2*e)/4) if t<=(pi-2*e)/3 else sin(end-t/2)
    return absolute(0,t,a)+absolute(t,pi,b)+absolute(0,pi,lower)+2*e*(b+lower)

def direct(shape,t,e,N=65536):
    shape.theta[999]=t
    split=180 if t>shape.theta[180] else 0
    nodes=[0,999,180,360] if split==0 else [0,180,999,360]
    return dual([Arc(shape,i,j,N) for i,j in zip(nodes,nodes[1:])],e)

if __name__=='__main__':
    records=[]
    circle=Geometry(2,0)
    for e in errors:
        end=pi/2-e
        opt=optimum(e)
        base=analytic(end,e)
        print('error',e,'angle',degrees(opt),'radius',analytic(opt,e),'baseline',base,'quadratic coefficient',cos(end/2)/2)
        for t in [opt,end,pi/2,pi-end,*[end-x for x in (.1,.01,.001)],
                  *[pi-end+x for x in (.1,.01,.001)],*[radians(d) for d in angles]]:
            r=analytic(t,e)
            num=direct(circle,t,e)
            records.append(dict(error=e,angle=degrees(t),radius=r,observed=num,difference=abs(r-num),gain=base-r))
    save('circle',records)
    gap=max(r['difference'] for r in records)
    print('maximum difference',gap)
    assert gap<=1e-7
