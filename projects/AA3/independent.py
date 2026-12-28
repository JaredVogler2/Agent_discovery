"""Global fractional coverage LP with exact integer certificate checks."""
import csv,sys
from itertools import product
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
import numpy as np

def audit(path,field):
    rows=list(csv.DictReader(open(path)))
    pairs=[list(product(map(int,r['L'].split()),map(int,r['R'].split()))) for r in rows]
    weights=np.array([int(r[field]) for r in rows])
    E=sorted(set().union(*pairs))
    m,n=len(E),len(rows)
    idx={e:i for i,e in enumerate(E)}
    # Nonnegative variables, row and column caps, pattern coverage and its cap.
    left={k:i for i,k in enumerate(sorted({a for a,b in E}))}
    right={k:i+len(left) for i,k in enumerate(sorted({b for a,b in E}))}
    coords=[(i,m+i,1) for i in range(n)]+[(n+i,m+i,1) for i in range(n)]
    coords += [(i,idx[e],-1) for i,P in enumerate(pairs) for e in P]
    coords += [(2*n+k,i,1) for i,(a,b) in enumerate(E) for k in (left[a],right[b])]
    i,j,v=zip(*coords)
    A=coo_matrix((v,(i,j)),dtype=np.int64).tocsr()
    b=np.ones(A.shape[0],dtype=np.int64)
    b[:n]=0
    c=np.r_[np.zeros(m,dtype=np.int64),weights]
    fit=linprog(-c,A_ub=A,b_ub=b,method='highs-ds')
    assert fit.success
    x=np.rint(fit.x).astype(np.int64)
    scale=10**6
    y=np.rint(-scale*fit.ineqlin.marginals).astype(np.int64)
    assert (x>=0).all() and (A@x<=b).all()
    assert (y>=0).all() and (A.T@y>=scale*c).all()
    assert (b@y)//scale==c@x
    total=sum(weights)
    loss=total-c@x
    print(path,field,total,loss,round(100*loss/total,6))
for path in sys.argv[1:]:
    audit(path,'n')
    if path.endswith('-40.csv'): audit(path,'interior')
