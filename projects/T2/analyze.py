"""Contains modified Copernicus Sentinel data 2021. Fixed paired detector supports."""
import json,sys,csv
from pathlib import Path
import numpy as np

resp=json.loads(Path('response.json').read_text())
L,U=np.array(resp['bounds']).T
W=np.array(resp['weights'][:5])
V=np.array(resp['weights'][-1])
OUT=V[1:]*(U[-1]-L[-1])/2
CONST=L[-1]+(V[0]+1)*(U[-1]-L[-1])/2


def read(site):
    f=np.load(site+'.npz',allow_pickle=False)
    dn=f['dn']
    x=dn[...,:8]/np.array([40000,40000]+[10000]*6)
    scl=dn[...,8]
    valid=((x>0)&(x<=1)).all(axis=-1)
    clean=valid&np.isin(scl,(4,5))
    within=((x>=L[:8])&(x<=U[:8])).all(axis=-1)
    return x,scl,valid,clean,within,f['sun_zenith']


def hidden(x,sun):
    spectra=(x-L[:8])*2/(U[:8]-L[:8])-1
    angles=(np.cos(np.radians([5,sun]))-L[8:10])*2/(U[8:10]-L[8:10])-1
    return spectra@W[:,1:9].T+W[:,0]+W[:,9:11]@angles


def score(z):
    return CONST+np.tanh(z)@OUT


def date_values(x,sun,clip):
    z=hidden(x,sun)
    center=hidden(x.mean(0),sun)
    affine=np.max(abs(z.mean(0)-center))
    assert affine<1e-10
    def f(v):
        y=score(v)
        return np.clip(y,0,1) if clip else y
    F=f(z).mean()
    C=f(center)
    delta=z-center
    H=np.tanh(center)
    factor=-OUT*H*(1-H*H)
    J2=factor@np.mean(delta**2,0)
    diag=factor@((W[:,1:9]**2)@(x.var(0)*(2/(U[:8]-L[:8]))**2))
    bound=np.abs(OUT)@np.mean(abs(delta)**3,axis=0)/3
    if not clip:
        assert abs(F-C-J2)<=bound+1e-10
    middle=np.array([f(center+a*delta).mean() for a in (.25,.5,.75)])
    excess=max(0.,middle.max()-max(F,C),min(F,C)-middle.min())
    return [F,C,J2,diag,bound,affine,excess,*middle]


def run(site):
    x,scl,valid,clean,within,zen=read(site)
    joint=clean.all(0)
    with open(site+'-qa.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('date total valid clean clean4 clean5 joint joint4 outside_inputs outside_output'.split())
        for i,month in enumerate(('July','September')):
            response=score(hidden(x[i,joint],35))
            out.writerow([month,joint.size,valid[i].sum(),clean[i].sum(),
                          (clean[i]&(scl[i]==4)).sum(),(clean[i]&(scl[i]==5)).sum(),joint.sum(),
                          (joint&(scl[i]==4)).sum(),(joint&~within[i]).sum(),((response<0)|(response>1)).sum()])
    with open(site+'-cells.csv','w',newline='') as f,open(site+'-scores.csv','w',newline='') as g:
        out,summary=csv.writer(f),csv.writer(g)
        cols='F C J2 diag bound affine excess a25 a50 a75'.split()
        out.writerow(['mode','width_m','row','col','n',*[d+'_'+k for d in ('jul','sep') for k in cols]])
        summary.writerow('mode width_m total eligible affected F_loss C_loss opposite tie MAE MAE_corrected MAE_diagonal mean_bound max_affine overshoots max_overshoot'.split())
        for mode,s in [('base',20),('clip',20),('domain',20),('sun',20),('veg',20),('base',10),('base',40)]:
            mask=joint.copy()
            if mode=='domain':
                mask&=within.all(0)
            if mode=='veg':
                mask&=(scl==4).all(0)
            rows=[]
            for i in range(0,400,s):
                for j in range(0,400,s):
                    keep=mask[i:i+s,j:j+s]
                    if keep.sum()<.9*s*s:
                        continue
                    res=np.array([date_values(x[d,i:i+s,j:j+s][keep],zen[d] if mode=='sun' else 35,mode=='clip') for d in (0,1)])
                    out.writerow([mode,s*20,i,j,keep.sum(),*res.ravel()])
                    rows.append(res)
            head=[mode,s*20,(400//s)**2,len(rows)]
            if not rows:
                summary.writerow(head+['']*12)
                continue
            r=np.stack(rows)
            a,b,c,d=(r[:,1,:4]-r[:,0,:4]).T
            diff=a-b
            stats=[(abs(diff)>=.02).sum(),((a<=-.02)&(b>=0)).sum(),((b<=-.02)&(a>=0)).sum(),
                   (a*b<0).sum(),(a*b==0).sum(),abs(diff).mean()]
            if mode=='clip':
                corr=['','','']
            else:
                corr=[abs(diff-c).mean(),abs(diff-d).mean(),r[:,:,4].sum(1).mean()]
            summary.writerow([*head,*stats,*corr,r[:,:,5].max(),(r[:,:,6]>=.005).sum(),r[:,:,6].max()])


if __name__=='__main__':
    run(sys.argv[1])
