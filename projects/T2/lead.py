"""Independent block loops with an affine map to hidden preactivations."""
import json,sys
import numpy as np
cfg=json.load(open('response.json'))
lo,hi=np.array(cfg['bounds']).T
W=np.array(cfg['weights'][:-1])
a=np.array(cfg['weights'][-1][1:])*(hi[-1]-lo[-1])/2
g=2*(np.cos(np.deg2rad([5,35]))-lo[8:10])/(hi[8:10]-lo[8:10])-1
M=W[:,1:9]*2/(hi[:8]-lo[:8])
b=W[:,0]-W[:,1:9].sum(1)-M@lo[:8]+W[:,9:11]@g
def evaluate(name):
    x=np.load(name+'.npz')['dn'].astype(float)
    r=x[...,:8]/40000
    r[...,2:]*=4
    mask=np.all(np.isin(x[...,8],[4,5])&(r.min(-1)>0)&(r.max(-1)<=1),axis=0)
    results=[]
    for i in range(0,400,20):
        for j in range(0,400,20):
            m=mask[i:i+20,j:j+20]
            if m.sum()<360:continue
            z=r[:,i:i+20,j:j+20][:,m]@M.T+b
            t=z.mean(1)
            v=np.tanh(t)
            coarse=v@a
            fine=np.tanh(z).mean(1)@a
            adjusted=coarse-(v*(1-v*v)*z.var(1))@a
            overshoot=0
            for alpha in (.25,.5,.75):
                mid=np.tanh(alpha*z+(1-alpha)*t[:,None]).mean(1)@a
                overshoot=max(overshoot,(mid-np.maximum(fine,coarse)).max(),(np.minimum(fine,coarse)-mid).max())
            results.append([y[1]-y[0] for y in (fine,coarse,adjusted)]+[overshoot])

    f,c,r,o=np.array(results).T
    print(name,len(f),sum(abs(f-c)>=.02),sum((f<=-.02)&(c>=0)),sum((c<=-.02)&(f>=0)))
    print('MAEs and max overshoot',*(round(float(n),10) for n in (abs(f-c).mean(),abs(f-r).mean(),max(o))))
for panel in sys.argv[1:]:evaluate(panel)
