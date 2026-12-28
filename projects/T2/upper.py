"""Numerical bounds by joint quadratic fits."""
from lead import np,a,b,M
from scipy.optimize import linprog
import csv

def compute(site):
    raw=np.load(site+'.npz')['dn']
    r=raw[...,:8]/np.array([40000,40000]+[10000]*6)
    mask=(np.isin(raw[...,8],[4,5])&(r.min(-1)>0)&(r.max(-1)<=1)).all(0)
    u,v=np.triu_indices(17)
    k=0
    for i in range(0,400,20):
        for j in range(0,400,20):
            m=mask[i:i+20,j:j+20]
            if m.sum()<360:continue
            z=r[:,i:i+20,j:j+20][:,m]
            y=np.diff(np.tanh(z@M.T+b)@a,axis=0)[0]
            x=np.hstack(z)
            x=(x-x.mean(0))/np.maximum(1e-9,x.std(0))
            x=np.column_stack((np.ones(len(x)),x))
            A=x[:,u]*x[:,v]
            beta=np.linalg.lstsq(A,y,rcond=1e-12)[0]
            residual=y-A@beta
            first=abs(residual).mean()
            bound=first

            if first>=.004999:
                result=linprog(-residual,A_eq=A.T,b_eq=np.zeros(A.shape[1]),bounds=(-1,1))
                assert result.success and abs(A.T@result.x).max()<1e-6
                assert abs(result.x).max()<1+1e-8
                bound=abs(residual+A@result.eqlin.marginals).mean()
                assert abs(bound-y@result.x/len(y))<1e-7
            yield [site,i,j,int(k%4==0),float(first),float(bound)]
            k+=1

with open('upper.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['site','row','column','subset','initial','final'])
    for site in ('valley','iowa','sierra'):
        rows=list(compute(site))
        w.writerows(rows)
        print(site,len(rows),sum(x[-2]>=.004999 for x in rows),max(rows,key=lambda x:x[-1]))
