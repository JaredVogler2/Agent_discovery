"""Evaluate the CNEOS scenarios against the frozen public extract."""
import csv
from math import sin,cos,radians,hypot,sqrt
from collections import Counter
from earth import box,geometry,mechanics,scalar,vector,vector_corners,single,norm,EPS,E2,A

def width(z):
    return .5*10**(-len(z.partition('.')[2]))
def evaluate(row):
    sign=lambda k: -1 if row[k+'-dir'] in 'SW' else 1
    phi,lam=[float(row[k])*sign(k) for k in ('lat','lon')]
    lat,lon=box(phi,.05),box(lam,.05)
    complete=bool(row['alt'])
    h=box(float(row['alt']),.20) if complete else (0.,150.)
    vv=[row['v'+k] for k in 'xyz']
    x,y,z=map(float,vv)
    v=[box(float(t),.05) for t in vv]
    magnitude=hypot(x,y,z)
    speed=norm(*v)
    data=dict(date=row['date'],complete=int(complete),speed=magnitude,
              naive=int(magnitude<11.2),published_naive=int(float(row['vel'])<11.2))
    if complete:
        h0=float(row['alt'])
        point=vector([box(j,0) for j in (x,y,z)],(phi,phi),(lam,lam),(h0,h0))
        rho,r=single(phi,h0)
        no=mechanics((magnitude,magnitude),(r,r))
        radial=(rho*(x*cos(radians(lam))+y*sin(radians(lam)))+
                 z*(A*(1-E2)/sqrt(1-E2*sin(radians(phi))**2)+h0)*sin(radians(phi)))/r
        data.update(nominal=point['sign'],nominal_low=point['low'],raw=no['sign'],
                    upward=int(radial>EPS))
    else:
        data.update(nominal='',nominal_low='',raw='',upward='')
    main=vector(v,lat,lon,h)
    min_corner,max_corner=vector_corners(v,lat,lon,h,main)
    data.update(min_corner=min_corner,max_corner=max_corner)
    lit_lat=box(phi,width(row['lat']))
    literal=vector([box(float(t),width(t)) for t in vv],lit_lat,box(lam,width(row['lon'])),
                   box(float(row['alt']),.15+width(row['alt'])) if complete else h)
    data.update(main)
    data.update(no_rotation=vector(v,lat,lon,h,False)['sign'],
                free=scalar(speed,lat,h)['sign'],
                entry=scalar(speed,(-90.,90.),(85.,150.))['sign'],
                literal=literal['sign'])
    for u in (.5,1.):
        data[f'err{u}']='+' if main['low']>u+EPS else '-' if main['high']<-u-EPS else '?'
    return data

def tally(rows):
    return dict(Counter(rows))
def run():
    with open('jpl.csv') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==1050
    assert all(r['lat'] and r['lon'] and r['vy'] and r['vz'] for r in rows if r['vx'])
    out=[evaluate(r) for r in rows if r['vx']]
    for r in out:
        if r['sign']=='?':
            assert r['min_corner'] < -EPS and r['max_corner'] > EPS
    with open('cneos.csv','w') as f:
        w=csv.DictWriter(f,list(out[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(out)
    for name,pred in [('1988-2014',lambda r:r['date']<'2015'),('2015-25',lambda r:r['date']>='2015'),('all',lambda r:True)]:
        group=[r for r in out if pred(r)]
        print(name,'records',sum(pred(r) for r in rows),'vectors',len(group),'complete',sum(r['complete'] for r in group))
        for k in ['naive','published_naive','raw','nominal','sign','free','entry','no_rotation','literal','upward','err0.5','err1.0']:
            print(k,tally(r[k] for r in group))
        print('naive negative nominal,primary',tally((r['nominal'],r['sign']) for r in group if r['naive']))
        print('strictly negative after increments',*[sum(r['need']>inc+EPS for r in group) for inc in (.5,1,2,4)])
        for r in group:
            if r['naive'] or r['sign']!='+' or r['entry']!='+':
                print(r['date'],*(round(r[k],5) if isinstance(r[k],float) else r[k] for k in ('speed','nominal','sign','low','high','need','entry','literal')))
if __name__=='__main__':
    run()
