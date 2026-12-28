"""Check extreme primal and dual vectors and summarize the registered subsample."""
import numpy as np
from moments import blocks,score,hidden

m=np.genfromtxt('moments.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
assert len(m)==220
for label in ['valley','iowa','sierra','valley+iowa']:
    rows=m[np.isin(m['site'],label.split('+'))]
    print(label,len(rows),'MAE',rows['J2_residual'].mean())
    for col,obs in [('D','F_delta'),('clip','clipped_delta')]:
        for i in '1234':
            d=rows[col+i]
            print(col+i,'mean, max, ambiguous signs',d.mean(),d.max(),(abs(rows[obs])<d-1e-10).sum())
for k in 'cond dropped gap moment box nesting'.split():
    print(k,m[k].max())
r=m[m['D4'].argmax()]
x=next(data for i,j,data in blocks(r['site']) if (i,j)==(r['row'],r['col']))
delta,h,fit=np.loadtxt('witness.csv',delimiter=',',skiprows=1).T
assert abs(delta-np.diff(score(hidden(x,35)),axis=0)[0]).max()<1e-12
assert abs(h).max()<=1+1e-8
Z=np.column_stack((np.ones(len(h)),x[0],x[1]))
err=(Z.T@(h[:,None]*Z))/len(h)
assert abs(err).max()<1e-6
i,j=np.triu_indices(17)
A=Z[:,i]*Z[:,j]
beta,residual,rank,s=np.linalg.lstsq(A,fit,rcond=1e-13)
assert abs(A@beta-fit).max()<1e-6
primal=delta@h/len(h)
dual=abs(delta-A@beta).mean()
assert abs(primal-r['D4'])<1e-8 and abs(dual-primal)<1e-6
print('extreme',r['site'],r['row'],r['col'],len(h),'moment discrepancy',abs(err).max())
print('rank',rank,'primal',primal,'dual',dual,'responses',delta.mean()-primal,delta.mean()+primal)
