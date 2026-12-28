"""Conservative interval operations for stage comparisons in km and seconds."""
from math import radians,cos,sin,pi,ceil,floor,hypot,sqrt
from itertools import product

A=6378.137
F=1/298.257223563
E2=F*(2-F)
OMEGA=7.292115e-5
MU=398600.4418
EPS=1e-8

def box(x,w):
    return (x-w,x+w)
def scale(x,w):
    return min(x[0]*w,x[1]*w),max(x[0]*w,x[1]*w)
def mul(x,y):
    a=[u*v for u in x for v in y]
    return min(a),max(a)
def add(x,y):
    return x[0]+y[0],x[1]+y[1]
def mag(x):
    a,b=x
    return (0 if a<=0<=b else min(abs(a),abs(b))),max(abs(a),abs(b))
def norm(*coords):
    bounds=[mag(z) for z in coords]
    return tuple(hypot(*parts) for parts in zip(*bounds))
def trig(degrees,sine=False):
    # cos(t-pi/2) = sin(t), extrema at integer multiples of pi
    a,b=[z-(90 if sine else 0) for z in degrees]
    v=[cos(radians(a)),cos(radians(b))]
    v.extend((-1.)**k for k in range(ceil(a/180),floor(b/180)+1))
    return min(v),max(v)

def single(lat,h):
    s,c=sin(radians(lat)),cos(radians(lat))
    n=A/sqrt(1-E2*s*s)
    rho=(n+h)*c
    return rho,hypot(rho,(n*(1-E2)+h)*s)

def geometry(lat,h):
    # Radius and rotation speed decrease with absolute latitude for fixed
    # nonnegative altitude and increase with altitude. Also true down to -1 km.
    assert h[0]>=-1 and h[1]<1000 and -90<=lat[0]<=lat[1]<=90
    lo,hi=mag(lat)
    return tuple(zip(single(hi,h[0]),single(lo,h[1])))

def mechanics(speed,radius):
    escape=(sqrt(2*MU/radius[1]),sqrt(2*MU/radius[0]))
    margin=(speed[0]-escape[1],speed[1]-escape[0])
    energy=(speed[0]**2/2-MU/radius[0],speed[1]**2/2-MU/radius[1])
    sign='+' if margin[0]>EPS else '-' if margin[1]<-EPS else '?'
    return dict(vmin=speed[0],vmax=speed[1],emin=energy[0],emax=energy[1],
                low=margin[0],high=margin[1],need=max(0.,-margin[1]),sign=sign)

def scalar(v,lat,h,rotation=True):
    rho,r=geometry(lat,h)
    b=rho[1]*OMEGA if rotation else 0.
    return mechanics((max(0,v[0]-b),v[1]+b),r)

def vector(v,lat,lon,h,rotation=True):
    rho,r=geometry(lat,h)
    vx,vy,vz=v
    if rotation:
        vx=add(vx,scale(mul(rho,trig(lon,True)),-OMEGA))
        vy=add(vy,scale(mul(rho,trig(lon)),OMEGA))
    return mechanics(norm(vx,vy,vz),r)

def check(lhs,rhs):
    for a,b in [('low','high'),('vmin','vmax'),('emin','emax')]:
        assert lhs[a]-EPS<=rhs[a]<=rhs[b]<=lhs[b]+EPS,(lhs,rhs)

def vector_corners(v,lat,lon,h,outer):
    actual=[]
    for phi,lamb,z,vx,vy,vz in product(lat,lon,h,*v):
        rho,r=single(phi,z)
        speed=hypot(vx-OMEGA*rho*sin(radians(lamb)),vy+OMEGA*rho*cos(radians(lamb)),vz)
        m=mechanics((speed,speed),(r,r))
        check(outer,m)
        actual.append(m["high"])
    return min(actual),max(actual)

def free_corners(v,lat,h,outer):
    for phi,z,s,sgn in product(lat,h,v,(-1,1)):
        rho,r=single(phi,z)
        speed=abs(max(0,s)+sgn*OMEGA*rho)
        check(outer,mechanics((speed,speed),(r,r)))
