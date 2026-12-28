"""Width-weighted necklace check and unconstrained director least squares."""
from collections import Counter
import numpy as np
import csv

def solve(trace,marks,e,k):
    b=np.asarray(marks)/4
    g=1-(b+np.roll(b,-1))/2
    d=.04*(np.roll(trace,-1)-trace)
    length=np.hypot(g+e,d)
    start=np.hypot(g,d)
    alpha=np.arctan2(d,g+e)
    I=np.eye(len(g))
    shift=np.roll(I,-1,axis=0)
    matrix=np.vstack((I,shift,np.sqrt(k)*(shift-I)))
    target=np.r_[alpha,alpha,np.zeros(len(g))]
    angle=np.linalg.lstsq(matrix,target,rcond=None)[0]
    residual=matrix@angle-target
    assert np.max(abs(matrix.T@residual))<1e-12
    strain=np.sum((length-start)**2/start)/2
    rotation=residual@residual/2
    if k==0:assert abs(rotation-np.sum((alpha-np.roll(alpha,1))**2)/4)<1e-12
    deriv=np.sum((length-start)*(g+e)/length/start)
    deriv+=np.sum((angle+shift@angle-2*alpha)*d/length**2)
    return np.array([strain+rotation,deriv,rotation])

def signature(bits,own,other):
    counts=Counter()
    for seq,w in zip(bits,own):
        z=tuple(zip(seq,other))
        counts[min(z[j:]+z[:j] for j in range(len(z)))]+=w
    return counts

hist={}
with open('independent.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['cell','axis','e','k','energy','derivative','rotation'])
    for rec in csv.DictReader(open('inputs.csv')):
        p,q=int(rec['p']),int(rec['q'])
        r,c=[[p if i=='1' else q for i in rec[key]] for key in ('rows_broad','cols_broad')]
        bits=np.array(list(map(int,rec['row_major_bits']))).reshape(len(r),len(c))
        for axis,x,u,v in [('rows',bits,r,c),('cols',1-bits.T,c,r)]:
            assert np.all(x.sum(axis=1)==len(v)//2)
            key=p,q,axis
            h=signature(x,u,v)
            if rec['cell']=='A':hist[key]=h
            else:assert h==hist.pop(key)
            if p!=2 or q!=1:continue
            for e in [0,.01,.05,.1]:
                for k in [0,.1,1,10]:
                    a=sum(w*solve(seq,v,e,k)/4 for seq,w in zip(x,u))
                    out.writerow([rec['cell'],axis,e,k,*[f'{y:.12f}' for y in a]])
assert not hist
