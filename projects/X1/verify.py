"""Outward checks of the proposed 32-interval mixed brackets using only cases and proposals."""
from mpmath import iv
import csv
import numpy as np

iv.dps=25
RAD=iv.pi/180
K=10**14
N=32


def independent(a,b,mode,d,t):
    total=0
    for x,y,m in zip(a,b,mode):
        B=y+(2*d*t if m=='S' else -2*d*t)
        # Evaluate log magnitudes at locally optimal beta by tangent quotients.
        X=x if m=='S' else 180-x
        v=iv.tan(B*RAD/2)/iv.tan(X*RAD/2)
        total+=d*(1 if m=='S' else -1)*iv.log((1+v)/(1-v))
    return total


def endpoint(a,b,mode,d,t,upper):
    # A lower budget needs an upper bound on the continuous score.
    # An upper budget needs a lower bound on one grid maximum.
    step=RAD*t/N
    tail=0
    W=[]
    i,j=np.indices((N+1,N+1))
    for x,y,m in zip(a,b,mode):
        op=iv.sin if m=='S' else iv.cos
        plus=(m=='S')==(d==1)
        db=N-np.maximum(i,j) if plus else -np.minimum(i,j)
        weight=np.zeros_like(i,dtype=np.int64)
        for sign in (1,-1):
            base=(x+sign*y)*RAD/2
            if sign==d and upper:
                edge=base+(-1 if m=='S' else 1)*t*RAD
                tail+=step**2/(2*op(edge)**2)
            idx=j-i+sign*db
            assert idx.min()>=-N and idx.max()<=N
            terms=[]
            for k in range(-N,N+1):
                val=sign*d*K*iv.log(op(base+k*step))
                # int truncates toward zero. One extra unit guarantees outward rounding.
                terms.append(int(val.b)+1 if upper else int(val.a)-1)
            assert max(map(abs,terms))<10**16
            weight+=np.array(terms,dtype=np.int64)[idx+N]
        W.append(weight)
    # Integer Bellman recursion for each possible initial shift.
    path=W[0]
    for layer in W[1:]:
        path=np.max(path[:,:,None]+layer[None,:,:],axis=1)
    result=int(path.diagonal().max())
    if upper:
        result+=int((K*tail).b)+1
    return result


def main():
    with open('cases.csv') as src:
        cases={r['id']:r for r in csv.DictReader(src) if r['family']=='mixed'}
    with open('proposals.csv') as src,open('certificates.csv','w',newline='') as dst:
        writer=csv.writer(dst)
        writer.writerow('id score_upper_at_lo score_lower_at_hi ratio_lower ratio_upper width_upper'.split())
        values=[]
        for p in csv.DictReader(src):
            k=p['id']
            if k not in cases:
                continue
            r=cases.pop(k)
            a,b=[[int(r[q+str(j)]) for j in range(1,5)] for q in ('alpha','beta')]
            mode=r['mode']
            d=int(p['direction'])
            t,L,H=[iv.mpf(p[key]) for key in ['ind','lo32','hi32']]
            tol=iv.mpf('1e-10')
            margin=min(min(y,x-y,180-x-y) for x,y in zip(a,b))
            assert 0<L and L<H and 2*H<margin and 4*(t+tol)<margin
            assert independent(a,b,mode,d,0)<0
            assert independent(a,b,mode,d,t-tol)<0<independent(a,b,mode,d,t+tol)
            lower_test=endpoint(a,b,mode,d,L,True)
            upper_test=endpoint(a,b,mode,d,H,False)
            assert lower_test<0<upper_test,(k,lower_test,upper_test)
            # Outward decimals with a full extra unit at 10^-9.
            unit=10**9
            lo=int((unit*L/(t+tol)).a)-1
            hi=int((unit*H/(t-tol)).b)+1
            w=int((unit*(H-L)/(t-tol)).b)+1
            writer.writerow([k,lower_test,upper_test,lo,hi,w])
            values.append((lo,hi,w))
    assert len(values)==427 and len(cases)==59
    lo,hi,w=np.array(values).T
    print('verified',len(values),'below 1% width',sum(w<10**7))
    print('ratio > 1.5',sum(lo>1500000000),'ratio < 1.5',sum(hi<1500000000),
          'unresolved',sum((lo<=1500000000)&(hi>=1500000000)))
    for name,v in zip(['lower','upper','width'],[lo,hi,w]):
        print(name,np.percentile(v/1e9,[0,25,50,75,95,100]))


if __name__=='__main__':
    main()
