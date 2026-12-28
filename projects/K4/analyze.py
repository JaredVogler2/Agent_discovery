"""Profile quarter-specific detector jitter under a common complex stellar amplitude."""
from pathlib import Path
import numpy as np
from templates import DIST,ANGLE
import csv,json

NAMES=['gauss','prf','smooth']


def norm(x):
    return np.linalg.norm(x,axis=-1)


def dot(x,y):
    return (x*y).sum(-1)


def distance(y,x):
    # RMS over four rolls. Coefficients are real for unit injections.
    b=dot(x,y)/dot(x,x)
    return norm(y-b[...,None]*x)/2


def quarter(z,xy,f,kind):
    if kind=='moments':
        A=np.column_stack([np.ones(len(xy)),np.array(xy)])
        U=np.linalg.qr(A,mode='reduced')[0]
        z=np.einsum('pa,...spc->...sac',U,z)
    left,right=z[...,0,:,0],z[...,1,:,0]
    D=(1-f)*z[...,0,:,1:]+f*z[...,1,:,1:]
    M=np.concatenate([left[...,None],D],axis=-1)
    U,s,_=np.linalg.svd(D,full_matrices=False)
    cond=np.linalg.cond(M)
    assert s.min()>1e-10 and cond.max()<1e10
    def project(a):
        b=a[...,None]
        return (b-U@(np.swapaxes(U,-2,-1)@b))[...,0]
    x,y=project(left),project(right)
    assert min(norm(x).min(),norm(y).min())>1e-9
    b=dot(x,y)/dot(x,x)
    single=norm(y-b[...,None]*x)
    self_fit=norm(x-(dot(x,x)/dot(x,x))[...,None]*x)
    return left,right,x,y,single,cond,self_fit


def full(zs,positions,f,kind):
    result=[quarter(z,p,f,kind) for z,p in zip(zs,positions)]
    left,right,x,y=[np.concatenate(v,axis=-1) for v in list(zip(*result))[:4]]
    single,cond,self_fit=[np.stack(v,axis=-1) for v in list(zip(*result))[4:]]
    indep=norm(single)/2
    original=distance(y,x)
    baseline=distance(right,left)
    rev=distance(x,y)
    assert (indep<=original+1e-10).all() and (original<=baseline+1e-10).all()
    if kind=='moments':
        assert single.max()<1e-10
    repeat=distance(*[np.concatenate([v]*4,axis=-1) for v in (result[0][3],result[0][2])])
    assert abs(repeat-single[...,0]).max()<1e-10
    return [original,baseline,rev,indep,single.max(-1),repeat,cond.max(-1),self_fit.max(-1)]


def main():
    geometry=json.loads(Path('geometry.json').read_text())
    with np.load('responses.npz') as src:
        data=[src['q'+str(i)] for i in range(8)]
    for k,model in enumerate(NAMES):
        print(model,'nonpositive',sum((z[k,...,0]<=0).sum() for z in data),
              'of',sum(z[k,...,0].size for z in data))
    fields='L known reverse independent single_max repeat_Q1 cond_max null'.split()
    with open('scores.csv','w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(['set','model','f','d','theta',*['m_'+v for v in fields],*['p_'+v for v in fields]])
        for start in [0,4]:
            pos=[g['xy'] for g in geometry[start:start+4]]
            zz=data[start:start+4]
            for f in (.2,.5):
                m=full(zz,pos,f,'moments')
                p=full(zz,pos,f,'pixels')
                assert (m[0]<=p[0]+1e-10).all()
                for k,name in enumerate(NAMES):
                    for i,d in enumerate(DIST):
                        for j,angle in enumerate(ANGLE):
                            writer.writerow([geometry[start]['kic'],name,f,d,angle,*[v[k,i,j] for v in m+p]])
                        if d==.25:
                            print(geometry[start]['kic'],name,f,'count L in range',
                                  ((m[0][k,i]>1e-7)&(m[0][k,i]<.1*m[1][k,i])).sum(),
                                  'ratio',np.median(p[0][k,i]/m[0][k,i]),
                                  'L median',np.median(m[0][k,i]))
                for metric in [m[0],m[1]]:
                    print('slope medians',np.median(np.log2(metric[0,2:0:-1,:]/metric[0,1::-1,:]),axis=-1))
                print('condition',m[6].max(),p[6].max(),'one',m[4].max(),'null',m[7].max(),p[7].max())


if __name__=='__main__':
    main()
