"""Least common relative tolerance, post-primary registered field follow-up."""
from field import prepare,Path,sys,np,pd,linprog,combinations

def fit(rows,lo,hi):
    a=np.vstack((rows,-rows))
    a=np.column_stack((a,-np.ones(len(a))))
    b=np.repeat([1,-1],len(rows))
    sol=linprog([0,0,0,1],a,b,bounds=[(lo,hi)]*3+[(0,None)],
                options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    assert sol.success
    assert abs(sol.fun-abs(rows@sol.x[:3]-1).max())<1e-8
    # Dual lower bound over the box by minimizing the Lagrangian.
    z=-sol.ineqlin.marginals
    assert z.min()>=-1e-10 and z.sum()<=1+1e-9
    coeff=z@a[:,:3]
    bound=np.minimum(coeff*lo,coeff*hi).sum()-z@b
    assert abs(bound-sol.fun)<1e-8
    return sol.fun,sol.x[:3],z

def run(obs,f,lo,hi):
    dates=list(obs)
    r=np.array([a.sum(axis=0)/g for g,a,e in obs.values()])
    idx=tuple(range(len(r)))
    def solve(ix):
        return fit(r[list(ix)],lo,hi)
    tol,x,z=solve(idx)
    def labels(ix):
        return '+'.join(dates[j] for j in ix)
    print(f,lo,hi,'pooled',tol,x)
    print('dual',[(dates[i%len(r)],'upper' if i<len(r) else 'lower',float(v)) for i,v in enumerate(z) if v>1e-10])
    singles={i:solve((i,))[0] for i in idx}
    pairs={ix:solve(ix)[0] for ix in combinations(idx,2)}
    def witness():
        for k in range(1,5):
            maximum=-1
            for sub in combinations(idx,k):
                t=singles[sub[0]] if k==1 else pairs[sub] if k==2 else solve(sub)[0]
                maximum=max(maximum,t)
                if abs(t-tol)<=1e-8:
                    return labels(sub)
            print('max over',k,'days',float(maximum))
        raise AssertionError('missing witness')
    print('smallest witness',witness())
    rows=[]
    for drop in (None,*idx):
        sub=tuple(i for i in idx if i!=drop)
        pooled,y,_=solve(sub)
        single=max(singles[i] for i in sub)
        pair=max(t for ix,t in pairs.items() if drop not in ix)
        assert pooled>=pair-1e-8 and pair>=single-1e-8
        rows.append(dict(filter=f,lower=lo,deleted='none' if drop is None else dates[drop],
                         single=single,pair=pair,pool=pooled,gap=pooled-pair,x0=y[0],x1=y[1],x2=y[2]))
    d=pd.DataFrame(rows)
    print(d.iloc[0][['single','pair','gap']].astype(float).values.tolist(),'delete-one gap>.005',sum(d.gap[1:]>.005+1e-8))
    print(d.iloc[1:][['single','pair','pool','gap']].agg(['min','max']).round(8).to_string())
    return d

if __name__=='__main__':
    obs=prepare(Path(sys.argv[1]))
    pd.concat([run(obs[f],f,l,2*l) for f in obs for l in [1.,2/3]]).to_csv('pool.csv',index=False,float_format='%.12g')
