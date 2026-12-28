"""Maximum jointly covered weight by a partial bipartite matching."""
from collections import Counter
from itertools import product
import numpy as np
from scipy.optimize import linprog,milp,LinearConstraint
from scipy.sparse import coo_matrix


def model(data,relax):
    edges=sorted({e for l,r in data for e in product(l,r)})
    a={k:i for i,k in enumerate(sorted({x for x,y in edges}))}
    b={k:i+len(a) for i,k in enumerate(sorted({y for x,y in edges}))}
    idx={e:i for i,e in enumerate(edges)}
    rows=[]
    for i,(x,y) in enumerate(edges):
        rows.extend([(a[x],i,1),(b[y],i,1)])
    rhs=[1]*(len(a)+len(b))
    weights=[0]*len(edges)
    for (l,r),n in data.items():
        # Identical row or column excludes selecting more than one incident edge.
        if relax or min(len(l),len(r))==1:
            for e in product(l,r): weights[idx[e]]+=n
        else:
            k=len(rhs)
            rows.extend((k,idx[e],-1) for e in product(l,r))
            rows.extend([(k,len(weights),1),(k+1,len(weights),1)])
            rhs.extend([0,1])
            weights.append(n)
    i,j,v=zip(*rows)
    mat=coo_matrix((v,(i,j)),shape=(len(rhs),len(weights)),dtype='int64').tocsr()
    return edges,mat,np.array(rhs,dtype='int64'),np.array(weights,dtype='int64')


def solve(data,relax=False):
    if not data: return 0,set(),0
    edges,A,b,w=model(data,relax)
    lp=linprog(-w,A_ub=A,b_ub=b,method='highs')
    assert lp.success
    x=lp.x
    if np.abs(x-np.rint(x)).max()>1e-7:
        ip=milp(-w,integrality=np.ones(len(w)),constraints=LinearConstraint(A,-np.inf,b),
                options={'mip_rel_gap':0.,'time_limit':120})
        if not ip.success: raise ValueError(ip.message)
        x=ip.x
    x=np.rint(x).astype('int64')
    assert (x>=0).all() and (A@x<=b).all()
    chosen={e for e,t in zip(edges,x) if t}
    score=sum(n*(len(chosen.intersection(product(l,r))) if relax
                 else bool(chosen.intersection(product(l,r)))) for (l,r),n in data.items())
    assert score==w@x
    # Exact integer check on a scaled LP dual. Rounding errors corrected on
    # vertex and cell upper bounds, whose coefficients are +1.
    scale=100000
    z=np.maximum(np.rint(-lp.ineqlin.marginals*scale),0).astype('int64')
    missing=scale*w-A.T@z
    B=A.tocsc()
    for j in np.nonzero(missing>0)[0]:
        top,bottom=B.indptr[j:j+2]
        target=B.indices[top:bottom][np.nonzero(B.data[top:bottom]>0)[0][-1]]
        z[target]+=missing[j]
    assert (A.T@z>=w*scale).all()
    upper=int(b@z)//scale
    assert upper>=score
    return score,chosen,upper
