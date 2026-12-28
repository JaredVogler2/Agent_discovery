"""No imports from fitting code. Rebuild all eligible rays and apply Rodrigues directly."""
import csv
import math as m
from collections import defaultdict

day=86164
spin=m.tau/day
n=m.tau/(365.256*86400)
e0=m.radians(23.44)
lat=m.radians(35)
peri=m.radians(282.94)


def raw(row,dt):
    L=m.radians(int(row['L']))
    t=float(row['nominal'])+420+dt
    e=0 if row['model']=='circle' else .0167
    f=L-peri
    E0=2*m.atan2(m.sqrt(1-e)*m.sin(f/2),m.sqrt(1+e)*m.cos(f/2))
    M=E0-e*m.sin(E0)+n*t
    E=M
    for _ in range(15):
        E=M+e*m.sin(E)
    u=peri+2*m.atan2(m.sqrt(1+e)*m.sin(E/2),m.sqrt(1-e)*m.cos(E/2))
    decl=m.asin(m.sin(u)*m.sin(e0))
    def RA(phi):
        return m.atan2(m.sin(phi)*m.cos(e0),m.cos(phi))
    H=RA(L)+spin*t-RA(u)
    def vertical(a,b):
        return m.sin(b)*m.sin(decl)+m.cos(b)*m.cos(decl)*m.cos(a)
    tilt=lat-m.radians(int(row['tilt']))
    h=H-spin*dt
    return vertical(H,lat),(-m.cos(decl)*m.sin(h),vertical(h,tilt+m.pi/2),vertical(h,tilt))


def rodrigues(rot,p):
    d=m.hypot(*rot)
    if d==0:
        return p
    u=[x/d for x in rot]
    dot=sum(a*b for a,b in zip(u,p))
    return tuple(m.cos(d)*y+(1-m.cos(d))*x*dot+
                 m.sin(d)*(u[i-2]*p[i-1]-u[i-1]*p[i-2]) for i,(x,y) in enumerate(zip(u,p)))


rows=defaultdict(list)
for r in csv.DictReader(open('inputs.csv')):
    if r['index']!='6':
        rows[r['case']].append(r)
fits={(r['case'],int(r['delta'])):r for r in csv.DictReader(open('finite.csv'))}
groups=defaultdict(list)
maxerr=0.
for case,items in rows.items():
    for dt in (600,1800):
        pairs=[raw(v,j) for j in (0,dt) for v in items]
        include=all(h>=m.sin(m.pi/12) and p[2]>=.30 for h,p in pairs)
        assert include==((case,dt) in fits)
        if not include:
            continue
        row=fits[case,dt]
        a,b,c=(float(row[k]) for k in ('p','q','h'))
        rot=[float(row[k]) for k in ('rx','ry','rz')]
        radius=0.
        valid=c>0
        for v,(_,d) in zip(items,pairs[6:]):
            x,y,z=rodrigues(rot,d)
            valid &= z>=.30
            radius=max(radius,abs(a-c*x/z-float(v['x']))/2,abs(b-c*y/z-float(v['y']))/2)
        assert int(valid)==int(row['valid'])
        err=abs(radius-float(row['radius_mm']))
        maxerr=max(err,maxerr)
        assert err<9e-11,(case,dt,err)
        groups[items[0]['model'],dt].append(radius if valid else m.inf)
for key,v in groups.items():
    print(*key,len(v),sum(x<=.05 for x in v),sum(x<=.005 for x in v))
print('largest absolute discrepancy mm',f'{maxerr:.3g}')
