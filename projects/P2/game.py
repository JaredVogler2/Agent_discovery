"""P2 independent zero-sum game calculation, primary panel."""
import csv
from itertools import product
import numpy as np
from scipy.optimize import linprog

channels=np.arange(2100,2401,5)
slope=(channels-2250)/150
corners=list(product([.5,1.5],[-.30,.30],[-.10,.10]))

def game(y,pairs):
    # Columns = signed residual tests plus a constant zero test.
    rows=[]
    for low,high in pairs:
        for a,b,c in corners:
            ref=y-b-c*slope
            rows.append(np.r_[ref-a*high,a*low-ref,0.])
    matrix=np.array(rows)
    m,n=matrix.shape
    solve=linprog(np.r_[np.zeros(n),-1],np.c_[-matrix,np.ones(m)],np.zeros(m),
                  [np.r_[np.ones(n),0]],[1],method='highs-ipm',
                  options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    assert solve.success,solve.message
    def prob(p):
        p=np.maximum(p,0)
        return p/p.sum()
    lower=min(matrix@prob(solve.x[:-1]))
    upper=max(prob(-solve.ineqlin.marginals)@matrix)
    assert -1e-12<=upper-lower<1e-7
    return (upper+lower)/2

with open('reflectance.csv') as f:
    data={(r['role'],r['class']):np.array([float(r[str(i)]) for i in range(2094,2407)]) for r in csv.DictReader(f)}
labels=sorted(k for role,k in data if role=='template')
assert len(labels)==12
if __name__=='__main__':
    print('query,template,fixed,shared,independent')
    for u,v in product(labels,repeat=2):
        y=data['query',u][channels-2094]
        x=data['template',v][channels[:,None]-2094+np.arange(-6,7)].T
        options=[(row,row) for row in x]
        fixed=game(y,options[6:7])
        shared=min(game(y,options[j:j+2]) for j in range(12))
        relaxed=game(y,[(x.min(axis=0),x.max(axis=0))])
        assert relaxed<=shared+1e-7 and shared<=fixed+1e-7
        print(u,v,*(f'{z:.9f}' for z in (fixed,shared,relaxed)),sep=',')
