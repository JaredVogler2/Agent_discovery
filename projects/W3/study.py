"""W3. Direct adversarial tests on normalized pressure directions."""
import csv
import math as m
import numpy as np


def cases():
    with open("design.csv") as f:
        return [list(map(float,row["values"].split())) for row in csv.DictReader(f)]


def emit(name,header,rows):
    with open(name+".csv","w",newline="") as f:
        out=csv.writer(f)
        out.writerow(header.split())
        out.writerows(rows)


def angle(x,y):
    # Determinant and inner product avoid arccos loss near coincident lines.
    a,b=x
    c,d=y
    return np.arctan2(np.abs(a*d-b*c),np.abs(np.conj(a)*c+np.conj(b)*d))


def line(theta,r,delay):
    z=np.exp(.5j*theta)
    return z.conjugate()+r*z,(z+r*z.conjugate())*np.exp(1j*delay)


def distances(theta,r,t,delay):
    for phi in (theta,m.pi-theta):
        a=line(phi,r,0)
        yield np.maximum(angle(a,line(phi,t,delay)),angle(a,line(phi,t,-delay)))


def lower(theta,g):
    beta=m.pi/4-m.atan(m.sqrt(1-g))
    return (m.atan(m.tan(theta/2)*m.tan(beta)),m.asin(m.sin(theta)*m.sin(beta)))


def witness(theta,g,pair):
    x=1j if pair else 1.
    y=x*m.sqrt(1-g)
    radius=0
    sep=0
    for phi in ([theta,m.pi-theta] if pair else [theta,theta]):
        for sig in (1,-1):
            a=np.array(line(phi,x,sig*1.15))
            b=np.array(line(phi,y,sig*1.15))
            # Remove an unobserved source phase before adding the unit vectors.
            mid=a/np.linalg.norm(a)+b/np.linalg.norm(b)*np.exp(-1j*np.angle(np.vdot(a,b)))
            radius=max(radius,angle(mid,a),angle(mid,b))
            sep=max(sep,angle(a,b))
    return sep,radius


def check():
    rng=np.random.default_rng(31093)
    phases=np.exp(1j*np.deg2rad(np.arange(0,360,10)))
    delays=np.deg2rad(np.arange(0,360,15))
    rows=[]
    angles,gaps,_=cases()
    for degrees in angles:
        theta=m.radians(degrees)
        control=angle(line(theta,1,0),line(theta,0,-theta))
        assert control<1e-12
        for g in gaps:
            n=20000
            first=rng.uniform(0,1-g,n)
            x=np.sqrt(1-first)*np.exp(1j*rng.uniform(0,2*m.pi,n))
            y=np.sqrt(np.maximum(0,1-g-first))*np.exp(1j*rng.uniform(0,2*m.pi,n))
            random=list(distances(theta,x,y,rng.uniform(0,2*m.pi,n)))
            grid=list(distances(theta,phases[:,None,None],m.sqrt(1-g)*phases[None,:,None],
                                delays[None,None,:]))
            for pair,expected in enumerate(lower(theta,g)):
                def least(vals):
                    return np.maximum.reduce(vals[:1+pair]).min()
                a,b=least(random),least(grid)
                sep,rad=witness(theta,g,pair)
                rows.append([degrees,g,pair,expected,a,b,sep,rad,control])
                assert min(a,b)>=expected-1e-9
                assert max(abs(sep-expected),abs(2*rad-expected))<=1e-9
    emit("checks","theta gap pair predicted random_min grid_min witness midpoint_radius no_swap",rows)


if __name__=="__main__":
    check()
