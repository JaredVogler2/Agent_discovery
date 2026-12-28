"""Positive channel LPs and direct position regression contrasts."""
import csv
from scipy.optimize import linprog
from scipy.linalg import lstsq
from synthetic import np,h,P,g0,design,delta,scale
rhs=np.array([1.,0,0,0,0])

def solve(c,A):
    res=linprog(c,A_eq=A,b_eq=rhs,method='highs',
                options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    if res.status==2:
        return None
    assert res.success,res.message
    assert min(res.x)>=-1e-9 and max(abs(A@res.x-rhs))<1e-9
    return res.x

def direct(N):
    z=np.arange(N+3)/80
    c,s=np.cos(2*np.pi*z),np.sin(2*np.pi*z)
    X=np.array([np.ones_like(z),z,z*z,z**4,c,s,z*c,z*s])
    target=np.zeros(8)
    target[3]=1
    for label,k in [('plain',4),('single',6),('double',8)]:
        u,_,rank,_=lstsq(X[:k],target[:k],lapack_driver='gelsd')
        assert rank==k and max(abs(X[:k]@u-target[:k]))<1e-10
        yield label,u*(24/g0/P**4)

def calculate(N):
    x,H,A=design(N)
    early=solve(H,A)
    if N<80:
        assert early is None
        return
    late=solve(-H,A)
    span=(late-early)@H
    S=N/80
    prediction=scale*(S-1)*(S+2*delta)
    assert abs(span-prediction)<1e-7
    fits=dict(direct(N))
    u=fits['double']
    D=np.diff(np.eye(len(u)),n=2,axis=0)/h**2
    q,_,_,_=lstsq(D.T,u)
    assert abs(q@H-1)<1e-9 and max(abs(A@q))<1e-9
    assert np.linalg.norm(q@D-u)<1e-9*np.linalg.norm(u)
    minus=np.maximum(0,-q)
    c=np.zeros(N+2)
    c[-1]=-1
    res=solve(c,np.column_stack((A,A@minus)))
    d=res[-1]
    lo=res[:-1]+d*minus
    hi=lo+d*q
    for w in [lo,hi]:
        assert min(w)>-1e-9 and max(abs(A@w-rhs))<1e-9
    assert d<=prediction+1e-7 and abs((hi-lo)@H-d)<1e-9
    for j in range(N+1):
        weights.writerow([N,j,q[j],lo[j],hi[j]])
    spans.writerow([N,early@H,late@H,span,prediction,d,d/prediction if N>80 else ''])
    if N>80:
        pair=np.zeros(N+1)
        pair[[0,40,80]]-=np.array([.25,.5,.25])
        pair[[N-80,N-40,N]]+=np.array([.25,.5,.25])
        assert abs(pair@H-prediction)<1e-12 and max(abs(A@pair))<1e-12
        fits['translated']=(pair@D)/prediction
    z=np.arange(N+3)/80
    t=z*P
    ratios=np.arange(950,1051)/1000
    band=np.exp(2j*np.pi*ratios[:,None]*z)
    for name,u in fits.items():
        assert max(abs(np.array([u.sum(),u@t,u@(t*t)/2,u@(g0*t**4/24)-1])))<1e-7
        if name!='plain':assert abs(u@band[50])<1e-7
        if name in ('double','translated'):assert abs(u@(z*band[50]))<1e-7
        response=abs(band@u)
        noise.writerow([N,name,np.linalg.norm(u),response[50],max(response),ratios[np.argmax(response)]])

if __name__=='__main__':
    def writer(path,header):
        f=open(path+'.csv','w')
        files.append(f)
        out=csv.writer(f,lineterminator='\n')
        out.writerow(header.split())
        return out
    files=[]
    spans=writer('spans','N min_H max_H span formula D ratio')
    weights=writer('weights','N j q early late')
    noise=writer('noise','N mode sd_E center_E max_E ratio_at_max')
    for N in range(79,121):
        calculate(N)
    for f in files:f.close()
