"""Direct three-equation solution at quarter-pixel separation."""
import json
import numpy as np
geometry=json.load(open('geometry.json'))
data=np.load('responses.npz')
for index in [1,2]:
    for first in (0,4):
        for f in (.2,.5):
            out=[]
            for j in range(first,first+4):
                xy=np.array(geometry[j]['xy'])
                rows=np.column_stack([np.ones(len(xy)),xy]).T
                z=rows@data['q'+str(j)][index,4]
                point=(1-f)*z[:,0,:,1:]+f*z[:,1,:,1:]
                matrix=np.concatenate([z[:,0,:,:1],point],axis=2)
                coef=np.linalg.solve(matrix,z[:,1,:,:1])
                out.append(coef[:,:,0])
            x=np.stack(out)
            r=x[:,:,0]
            assert r.min()>0
            c=np.exp((np.log(r.min(0))+np.log(r.max(0)))/2)
            plus=2*c/(c+r)
            minus=r*plus
            eps=np.maximum(abs(plus-1),abs(minus/c-1)).max(0)
            move=(.0005*np.linalg.norm(x[:,:,1:],axis=2)*plus).max(0)
            print(index,first,f,*[np.sum((eps<=e)&(move<=m)) for e,m in
                  [(.01,.0003),(.001,.0003),(.01,.0001)]],round(float(eps.max()),7),round(float(move.max()),8))

            # Additional necessary bound from nominal amplitude and uniqueness.
            lower=.0005*.99*np.linalg.norm(x[:,:,1:],axis=2).max(axis=0)
            print('smallest required',round(float(lower.min()),9),'exclusions',sum(lower>.0001))
            e=.01
            scale=(1-e)/(1+e)*r.max(0)
            opt=(1-e)*np.maximum(1,scale/r)
            assert opt.max()<=1+e+1e-12
            assert (r*opt/scale).max()<=1+e+1e-12
            assert (r*opt/scale).min()>=1-e-1e-12
            threshold=.0005*(opt*np.linalg.norm(x[:,:,1:],axis=2)).max(0)
            assert np.all(threshold>.0001) and np.all(threshold<.0003)
            print('sharp min max',*(round(float(t),10) for t in (threshold.min(),threshold.max())))
