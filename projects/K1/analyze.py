"""K1 held-out clock-shift stress test. Local standard time, hour starts."""
from collections import defaultdict
from datetime import datetime,timedelta
from itertools import product
import csv,gzip
import numpy as np
from retrieve import sites

t=np.arange(168)
omega=2*np.pi/24
harmonics=np.column_stack([np.cos(omega*t),np.sin(omega*t),np.cos(2*omega*t),np.sin(2*omega*t)])
design=np.column_stack([np.ones(168),t-83.5,harmonics])
root=np.sqrt(2)
v=np.array([1,root,1,root])
clock=omega*np.array([0,0,1,2])
methods=['joint','phase','daily','daily_minus_A','two_phase']


def load():
    series={s:np.full((4,3553,5),np.nan) for s in sites}
    used=set()
    with gzip.open('inputs.csv.gz','rt') as f:
        it=csv.reader(f)
        next(it)
        for r in it:
            site=r[0]
            d=datetime.fromisoformat(r[6])
            assert datetime.strptime(r[4]+r[5].zfill(4),'%Y%m%d%H%M')-d==timedelta(hours=1)
            i=(d-datetime(d.year,4,30)).days*24+d.hour
            key=site,d
            y=d.year-2021
            if key in used:
                series[site][y,i]=np.nan
            else:
                series[site][y,i]=list(map(float,r[7:]))
            used.add(key)
    return series


def fit(x):
    c=np.linalg.lstsq(design,x,rcond=None)[0]
    return c[2::2]-1j*c[3::2]


def features(a,b):
    assert min(abs(a))>0 and min(abs(b))>0
    return np.r_[np.log(abs(a)/abs(b)),np.angle(a*np.conjugate(b))]


def predict(f,base):
    z=f-base
    z[2:]=(z[2:]+np.pi)%(2*np.pi)-np.pi
    joint=np.linalg.lstsq(np.column_stack([v,clock]),z,rcond=None)[0][1]
    phase=(clock@z)/(clock@clock)
    return np.array([joint,phase,z[2]/omega,(z[2]-z[0])/omega,
                     (z[3]-root*z[2])/((2-root)*omega)])


def ideal():
    x=fit(harmonics[:,0]+harmonics[:,2])
    def deeper(d,s):
        return fit(sum(np.exp(-(.5+d)*np.sqrt(h))*np.cos(h*omega*(t-s)-(.5+d)*np.sqrt(h))
                       for h in (1,2)))
    ref=features(x,deeper(0,0))
    err=max(abs(predict(features(x,deeper(d,s)),ref)[0]-s)
            for d,s in product((-.2,0,.2),(-1,0,1)))
    print('ideal maximum absolute error',err)
    assert err<1e-9


def block(arr,i,pair,floor):
    m=24+168*i
    p=arr[m:m+168,0]
    moist=arr[m-24:m+168,1]
    x=arr[m-1:m+169,2+pair:4+pair]
    if not (np.all((0<=p)&(p<=500)) and np.all((0<=moist)&(moist<=1)) and
            np.all((-40<=x)&(x<=70))):
        return ['missing','','','','','',''],None
    rain=int(np.rint(10*p).sum())
    daily=np.rint(moist*1000).reshape(8,24).sum(axis=1)
    rise=max(daily[1:])-daily[0]
    label='dry' if rain<=10 else ('other' if rain<120 else ('wet' if rise>=600 else 'rain_only'))
    a=fit(x[1:169,0])
    b=fit(x[1:169,1])
    info=[rain/10,rise/24000,*abs(a),*abs(b)]
    if min(abs(a[0]),abs(b[0]))<.20 or min(abs(a[1]),abs(b[1]))<floor:
        return ['small_'+label,*info],None
    return [label,*info],np.array([features(a,fit(x[1-s:169-s,1])) for s in (-1,0,1)])


def metrics(y):
    # Dimensions: weeks, shifts, estimators.
    target=np.array([-1,0,1])[None,:,None]
    norm=abs(y-target)
    pred=(y>.5).astype(int)-(y<-.5).astype(int)
    contrast=abs(y-y[:,1:2,:]-target)[:,[0,2],:]
    return np.stack([norm.mean(axis=(0,1)),(pred==target).mean(axis=(0,1)),
                     (pred[:,1]!=0).mean(axis=0),norm.max(axis=(0,1)),
                     contrast.mean(axis=(0,1))],axis=1)


def save(name,header,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)


def main():
    ideal()
    raw=load()
    weeks=[]; calibration=[]; estimates=[]; station=[]; overall=[]
    for pair,floor in product((0,1),(.05,.10)):
        depth=['5-10','10-20'][pair]
        sums=defaultdict(list)
        for site,arr in raw.items():
            obs=[]
            for yi,i in product(range(4),range(21)):
                data,vals=block(arr[yi],i,pair,floor)
                weeks.append([depth,floor,site,2021+yi,i+1,*data])
                if vals is not None:
                    obs.append((yi,i,data[0],vals))
            dry=[f[1] for yi,i,label,f in obs if yi<2 and label=='dry']
            ref=np.median(dry,axis=0) if len(dry)>=4 else None
            calibration.append([depth,floor,site,len(dry),*(ref if ref is not None else ['']*4)])
            if ref is None:continue
            test=defaultdict(list)
            for yi,i,label,vals in obs:
                if yi<2 or label=='other':continue
                preds=np.array([predict(f,ref) for f in vals])
                for s,z,f in zip((-1,0,1),preds,vals):
                    estimates.append([depth,floor,site,2021+yi,i+1,label,s,*f,*z])
                test[label].append(preds)
            for label,cells in test.items():
                score=metrics(np.array(cells))
                for name,row in zip(methods,score):
                    station.append([depth,floor,site,label,len(cells),name,*row])
                if len(cells)>=4:sums[label].append((len(cells),score))
        for label in ('wet','dry','rain_only'):
            cells=sums[label]
            if not cells:
                print(depth,floor,label,'no eligible sites')
                continue
            mat=np.array([z for _,z in cells])
            mean=mat.mean(axis=0)
            mean[:,3]=mat[:,:,3].max(axis=0)
            for name,row in zip(methods,mean):
                overall.append([depth,floor,label,len(cells),sum(n for n,_ in cells),name,*row])
            print(depth,floor,label,len(cells),sum(n for n,_ in cells),'joint/phase MAE',
                  mean[0,0],mean[1,0],'joint correct',mean[0,1])
            if not pair and floor==.05 and label=='wet':
                delta=mat[:,0,0]-mat[:,1,0]
                if len(mat)>=4:
                    loo=(delta.sum()-delta)/(len(mat)-1)
                    print('primary delta',delta.mean(),'LOSO min/max',min(loo),max(loo))
                    print('predictions MAE, classification',delta.mean()<0,mean[0,1]>=.8)
                else:
                    print('coverage insufficient')
    save('weeks','depth floor site year week label rain_mm moisture_rise shallow1 shallow2 deep1 deep2',weeks)
    save('calibration','depth floor site dry_n A1 A2 P1 P2',calibration)
    save('estimates','depth floor site year week label shift A1 A2 P1 P2 '+' '.join(methods),estimates)
    suffix=' weeks method MAE correct false_alarm max_abs paired_MAE'
    save('station','depth floor site label'+suffix,station)
    save('summary','depth floor label sites'+suffix,overall)


if __name__=='__main__':
    main()
