"""Read Jülich paired Cloudnet products. See field-plan.md."""
from pathlib import Path
from itertools import combinations
import sys
from netCDF4 import Dataset
from scipy.optimize import linprog
from sim import run,signs,event,np,pd

def arr(n,k):
    return n[k][:].astype(float).filled(np.nan)

def load(p,k):
    with Dataset(p) as n:
        time=arr(n,'time')*3600
        dat=arr(n,k)
        valid=(time>=0)&(time<=86400)&np.isfinite(dat.reshape(len(time),-1)).all(axis=1)
        if k=='data_raw':
            assert n[k].dimensions==('time','diameter','velocity')
            valid&=dat.min(axis=(1,2))>=0
        t=time[valid]
        if len(t)<1420 or t[0]>301 or t[-1]<86099 or np.diff(t).max()>301 or np.diff(t).min()<=0:
            return None
        if k=='rainfall_amount':
            values=dat[valid]*1000
            return values[-1]-values[0] if np.diff(values).min()>=-.01 else None
        # Recover minute-grid boundaries in floating hours to 0.01 s.
        bins=np.minimum(287,np.floor(np.round(t,2)/300).astype(int))
        d=arr(n,'diameter')*1000
        area=arr(n,'effective_area')
        v=arr(n,'velocity')
        depth=(np.pi/6)*d**3*1e-6/area
        assert np.isfinite(depth[(d>=.25)&(d<=6)]).all()
        terminal=9.65-10.3*np.exp(-.6*d)
        result={}
        for f in [.5,.3]:
            a=np.zeros((288,3))
            e=np.zeros(3)
            for j,(lo,hi) in enumerate([(.25,1),(1,2),(2,7)]):
                mask=((d>=lo)&(d<hi)&(d<=6))[:,None] & (abs(terminal[:,None]-v)<=f*terminal[:,None])
                i,h=np.where(mask)
                obs=dat[:,i,h][valid]*depth[i]
                e[j]=obs.sum(axis=0)@(v[h]**2/2)
                np.add.at(a[:,j],bins,obs.sum(axis=1))
            result[f]=(a,e)
        return result

def prepare(root):
    obs={.5:{},.3:{}}
    log=[]
    for date in pd.date_range('2024-06-01','2024-08-31'):
        day=date.strftime('%Y%m%d')
        if day=='20240701':continue
        row=dict(day=day)
        log.append(row)
        dis=list(root.glob(day+'*parsivel*'))
        gauge=list(root.glob(day+'*pluvio*'))
        if not dis or not gauge:
            row['status']='unpaired'
            continue
        g=load(gauge[0],'rainfall_amount')
        row['gauge']=g
        if g is None or g<2:
            row['status']='gauge_quality' if g is None else 'below_2mm'
            continue
        data=load(dis[0],'data_raw')
        if data is None:
            row['status']='spectrum_quality'
            continue
        row['status']='paired'
        for f,(a,e) in data.items():
            row['depth'+str(f)]=a.sum()
            row['energy'+str(f)]=e.sum()
            if e.sum()>0:
                obs[f][day]=(g,a,e)
    pd.DataFrame(log).to_csv('days.csv',index=False,float_format='%.12g')
    return obs

def analyze(obs,f,scale,width):
    days=list(obs)
    gauges=np.array([g for g,a,e in obs.values()])
    s=[event(a*scale,e*scale) for g,a,e in obs.values()]
    t=np.array([r[0] for r in s])
    joint=linprog(np.zeros(3),np.vstack((t,-t)),np.r_[(1+width)*gauges,-(1-width)*gauges],bounds=(1,2))
    assert joint.status in (0,2)
    rows=[]
    for i,j in combinations(range(len(days)),2):
        row=run([s[i],s[j]],gauges[[i,j]],width)
        rows.append(dict(dayA=days[i],dayB=days[j],**row))
    df=pd.DataFrame(rows)
    print('filter',f,'scale',scale,'width',width,'n',len(days),len(df),'joint',joint.success)
    tag='s'+str(round(100*width))
    for m in ['i0','s0','i'+tag[1:],tag]:
        print(m,'empty',df[m+'l'].isna().sum(),'strict',(signs(df,m)!=0).sum())
    miss=df[tag+'l'].isna()
    gain=(signs(df,tag)!=0)&(signs(df,'s0')==0)
    print('new',gain.sum(),'vs raw,scaled',*((signs(df,tag)*(df[m]-1)<0).sum() for m in ['raw','scaled']))
    if (f,scale,width)==(.5,1,.1):
        loo=[]
        for d in days:
            use=(df.dayA!=d)&(df.dayB!=d)
            den=use&~miss&(signs(df,'s0')==0)
            loo.append([miss[use].sum(),miss[use].mean(),gain[use].sum(),gain[den].mean()])
        print('delete-one empty n / fraction, new n / fraction of feasible ambiguous')
        print(np.nanmin(loo,axis=0),np.nanmax(loo,axis=0))
    df.to_csv('field_%d_%d_%d.csv'%(round(f*100),round(scale*100),round(width*100)),index=False,float_format='%.12g')

if __name__=='__main__':
    obs=prepare(Path(sys.argv[1]))
    for f in obs:
        for scale,width in [(1,.1),(1,.05),(1,.2),(2/3,.1)]:
            analyze(obs[f],f,scale,width)
