"""Independent GSW computation with a direct contrast breakpoint search."""
import numpy as np
import csv,gzip,sys
import gsw
assert gsw.__version__=='3.6.20'
def check(data):
    baseline=data[data[:,4]>.01]
    local=np.sum(baseline.min(axis=1)<=.01)
    best=worst=len(data)
    for j in range(8):
        left,right=data[:,j]-.01,data[:,j+1]-.01
        cross=(left>0)!=(right>0)
        pos=left[cross]/(left[cross]-right[cross])
        for t in [0.,1.,*pos]:
            failures=(1-t)*left+t*right>1e-12
            worst=min(worst,failures.sum())
            best=min(best,failures[data[:,4]>.01].sum())
    return len(baseline),local,len(baseline)-best,worst

cruise=sys.argv[1]
with open('log'+cruise+'.csv') as f:
    info={r['name'].split('.')[0]:r for r in csv.DictReader(f) if r['status']=='ok'}
groups={c:{} for c in info}
with gzip.open('raw'+cruise+'.csv.gz','rt') as f:
    for r in csv.DictReader(f):
        groups[r['cast']][int(r['j'])]=r
for cast,rows in groups.items():
    meta=info[cast]
    lat,lon=float(meta['lat']),float(meta['lon'])
    def field(k):
        return np.array([list(map(float,r[k].split())) for r in rows.values()])
    temp,salt,p=map(field,('t0','s0','pressure'))
    C=gsw.C_from_SP(salt,temp,p)
    t=temp[:,8:15]
    press=p[:,8:15]
    densities=[]
    for shift in range(-4,5):
        sp=gsw.SP_from_C(C[:,8+shift:15+shift],t,press)
        if shift==0:assert np.max(abs(sp-salt[:,8:15]))<1e-8
        sa=gsw.SA_from_SP(sp,press,lon,lat)
        ct=gsw.CT_from_t(sa,t,press)
        densities.append(np.mean(gsw.rho(sa,ct,0)-1000,axis=1))
    levels=dict(zip(rows,np.array(densities).T))
    edges=np.array([levels[j]-levels[j+1] for j,r in rows.items() if int(r['edge'])])
    assert len(edges)==int(meta['edges'])
    print(cast,len(edges),*check(edges))

