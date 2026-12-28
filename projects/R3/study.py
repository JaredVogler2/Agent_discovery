"""Density calculations and registered controls."""
from solver import evaluate
import gsw,seawater as sw
import numpy as np
import csv,gzip,sys
from itertools import groupby

def casts(c):
    with open(f'log{c}.csv') as f:
        meta={r['name'][:-4]:r for r in csv.DictReader(f) if r['status']=='ok'}
    with gzip.open(f'raw{c}.csv.gz','rt') as f:
        for name,g in groupby(csv.DictReader(f),lambda r:r['cast']):
            rows=list(g)
            rec=meta.pop(name)
            j=np.array([int(r['j']) for r in rows])
            ix=np.array([i for i,r in enumerate(rows) if int(r['edge'])])
            assert len(ix)==int(rec['edges']) and np.all(j[ix]+1==j[ix+1])
            vals={k:np.array([np.fromstring(r[k],sep=' ') for r in rows]) for k in ('pressure','s0','s1','t0','t1')}
            yield name,float(rec['lon']),float(rec['lat']),j[ix],ix,vals
    assert not meta

def densities(data,channel,lon,lat,ix,quarter=False):
    t,s,p=data['t'+channel],data['s'+channel],data['pressure']
    c=gsw.C_from_SP(s,t,p)
    err=np.max(abs(s-gsw.SP_from_C(c,t,p)))
    assert err<1e-8
    lag=np.arange(-4,4.0001,.25) if quarter else np.arange(-8,9)
    positions=np.arange(8,15)[None,:]+lag[:,None]
    a=np.floor(positions).astype(int)
    b=np.ceil(positions).astype(int)
    cc=c[:,a]+(positions-a)*(c[:,b]-c[:,a])
    temp=t[:,None,8:15]
    press=p[:,None,8:15]
    sp=gsw.SP_from_C(cc,temp,press)
    sal=gsw.SA_from_SP(sp,press,lon,lat)
    ct=gsw.CT_from_t(sal,temp,press)
    def diff(v):
        z=v.mean(axis=2)
        assert np.all(np.isfinite(z))
        return z[ix]-z[ix+1]
    dy=diff(gsw.sigma0(sal,ct))
    alt=diff(sw.pden(sp,temp,press,0)) if channel=='0' and not quarter else None
    return dy,alt,err

def save(name,rows):
    with open(name+'.csv','w') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def run(c):
    measures=[]
    evidence=[]
    for name,lon,lat,j,ix,data in casts(c):
        q,alt,err=densities(data,'0',lon,lat,ix)
        z,_,err1=densities(data,'1',lon,lat,ix)
        d,_,_=densities(data,'0',lon,lat,ix,True)
        assert np.max(abs(q[:,4:13]-d[:,::4]))<1e-9
        both=z[:,8]>.01
        tested=[('base',q,4,.01),('small',q,4,.005),('large',q,4,.02),('short',q,2,.01),
                ('long',q,8,.01),('second',z,4,.01),('coincident',q,4,.01),('eos80',alt,4,.01)]
        for mode,y,b,h in tested:
            r,initial,sets=evaluate(y[:,8-b:9+b],b,h,both if mode=='coincident' else None)
            measures.append(dict(cast=name,mode=mode,edges=len(j),**r))
            if mode=='base':
                for index,level in enumerate(j):
                    evidence.append(dict(cast=name,j=level,zero=q[index,8],secondary=z[index,8],eos80=alt[index,8],
                                         intervals=' '.join(f'{a}:{b}' for a,b in sets[index]),
                                         contrasts=' '.join(map(str,q[index,:]))))
                assert r['I']==sum(d[:,16]>.01)
        pos=d[:,16]>.01
        fixes=(d<=.01)&pos[:,None]
        G=int(fixes.sum(axis=0).max())
        L=int(fixes.any(axis=1).sum())
        remain=(d>.01).sum(axis=0)
        measures.append(dict(cast=name,mode='direct',edges=len(j),I=int(pos.sum()),L=L,G=G,gap=L-G,
                             d=fixes.sum(axis=0).argmax()/4-4,min_remaining=int(remain.min()),
                             at=remain.argmin()/4-4,dense='',nearest=np.min(abs(d-.01))))
        print(c,name,'salinity roundtrip',max(err,err1))
    save(f'measures{c}',measures)
    save(f'edges{c}',evidence)
    totals=[]
    for mode in sorted(set(r['mode'] for r in measures)):
        rows=[r for r in measures if r['mode']==mode]
        sums={k:sum(r[k] for r in rows) for k in ('edges','I','L','G','gap','min_remaining')}
        n=sum(r['gap']>0 for r in rows)
        totals.append(dict(mode=mode,casts=len(rows),conflicts=n,**sums,maximum=max(r['gap'] for r in rows),
                           loo=min(n-int(r['gap']>0) for r in rows),dense_misses=sum(r['G']!=r['dense'] for r in rows if r['dense']!='')))
    save(f'summary{c}',totals)

if __name__=='__main__':
    for c in map(int,sys.argv[1:]):run(c)
