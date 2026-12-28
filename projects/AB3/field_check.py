"""Independent check on day selection and class depths."""
import sys,csv
from pathlib import Path
import numpy as np
from netCDF4 import Dataset

def read(name):
    with Dataset(Path(sys.argv[1])/name) as d:
        def get(k):
            return d[k][:].astype(float).filled(np.nan)
        t=get('time')*60
        if 'pluvio' in name:
            z=get('rainfall_amount')*1000
            keep=np.isfinite(z)
        else:
            z=get('data_raw')
            keep=(np.isfinite(z)&(z>=0)).all((1,2))
        keep&=(t>=0)&(t<=1440)
        t,z=t[keep],z[keep]
        if len(t)<1420 or t.min()>5 or t.max()<1435 or np.diff(t).max()>5+1/60:
            return None
        if z.ndim==1:
            if np.diff(z).min()<-.01 or z[-1]-z[0]<2: return None
            return z[-1]-z[0]
        D=get('diameter')*1000
        V=get('velocity')
        area=get('effective_area')
        limit=9.65-10.3*np.exp(-.6*D)
        use=(abs(V[None,:]-limit[:,None])<=.5*limit[:,None])&(D[:,None]>=.25)&(D[:,None]<=6)
        water=z.sum(0)*use*(np.pi*D**3/6.e6/area)[:,None]
        if (water*V**2).sum()<=0: return None
        return np.bincount(np.digitize(D,[1.,2.]),weights=water.sum(1),minlength=3)

days={}
for row in csv.DictReader(open('cloudnet.csv')):
    name=row['filename']
    days.setdefault(name[:8],{})[name.split('_')[2]]=read(name)
with open('field_check.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['date','gauge','small','medium','large'])
    for date,v in sorted(days.items()):
        if v.get('pluvio') is not None and v.get('parsivel') is not None:
            w.writerow([date,*[f'{x:.10f}' for x in [v['pluvio'],*v['parsivel']]]])

from itertools import combinations
from scipy.optimize import linprog
with open('field_check.csv') as f:
    vals={k:np.array(list(map(float,r))) for k,*r in list(csv.reader(f))[1:]}
with open('days.csv') as f:
    listed={r['day']:r for r in csv.DictReader(f) if r['status']=='paired'}
assert vals.keys()==listed.keys()
for day,(g,*depth) in vals.items():
    assert abs(float(listed[day]['gauge'])-g)<1e-8
    assert abs(float(listed[day]['depth0.5'])-sum(depth))<1e-8
for scale,width in [(1,5),(1,10),(1,20),(2/3,10)]:
    with open(f'field_50_{round(100*scale)}_{width}.csv') as f:
        pairs=list(csv.DictReader(f))
    assert {(r['dayA'],r['dayB']) for r in pairs}==set(combinations(sorted(vals),2))
    empty=0
    for r in pairs:
        a,b=vals[r['dayA']],vals[r['dayB']]
        t=np.array([a[1:],b[1:]])*scale
        y=np.array([a[0],b[0]])
        lp=linprog(np.zeros(3),np.vstack([t,-t]),np.r_[y*(1+width/100),-y*(1-width/100)],bounds=(1,2))
        assert lp.status in (0,2)
        assert lp.success==bool(r[f's{width}l'])
        empty+=not lp.success
    print(round(100*scale),width,len(vals),len(pairs),empty)
