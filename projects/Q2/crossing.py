"""Enclose threshold curves and bracket all possible ordering changes."""
from fit import *

nets=read()
n=64
a=np.arange(2*n)*np.pi/n
dirs=np.column_stack((np.cos(a),np.sin(a)))

def programs(name,inner,cap=None,slip=None):
    codes,_,_=nets[name]
    y,A=system(nets[name],'affine')
    limit=2*np.cos(np.pi/(2*n)) if inner else 2.
    out=[]
    for drop in combinations(range(8),2):
        kept=[i for i in range(8) if i not in drop]
        g,B=y[kept],A[kept]
        M=(dirs@B).reshape(-1,6)
        b=(g@dirs.T).ravel()
        if slip is None:
            lhs=np.c_[M,-b]
            rhs=np.full(len(b),limit)
            objective=np.r_[np.zeros(6),-1.]
            bounds=[(None,None)]*3+([(-cap,cap)]*3 if cap is not None else [(None,None)]*3)+[(0,None)]
        else:
            extra=np.c_[np.zeros((6,3)),np.vstack([np.eye(3),-np.eye(3)]),-np.ones(6)]
            lhs=np.vstack([np.c_[M,np.zeros(len(b))],extra])
            rhs=np.r_[limit+slip*b,np.zeros(6)]
            objective=np.r_[np.zeros(6),1.]
            bounds=[(None,None)]*6+[(0,None)]
        res=linprog(objective,A_ub=lhs,b_ub=rhs,bounds=bounds,method='highs',
                    options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        if res.status==2:continue
        assert res.success,res.message
        assert np.max(lhs@res.x-rhs)<1e-7
        beta=res.x[:6]
        value=res.x[-1]
        S=value if slip is None else slip
        residual=norm(g*S-B@beta)
        if inner:
            assert residual<=2+1e-7
            if slip is None:value*=min(1,2/residual)
            else:value=max(value,max(abs(beta[3:])))
        out.append((value,' '.join(codes[list(drop)]),residual))
    return (max if slip is None else min)(out)

if __name__=='__main__':
    results={}
    with open('gradient.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('design cap low high omit_inner omit_outer'.split())
        for name in ('peak','spread'):
            for cap in (0,.05,.20,.50,1,2,None):
                l,u=programs(name,True,cap),programs(name,False,cap)
                a,b=l[0]-1e-6,u[0]+1e-6
                assert a<=b
                w.writerow([name,cap if cap is not None else 'free',a,b,l[1],u[1]])
                results[name,cap]=a,b
    print('below .2',results['peak',.2][1],results['spread',0][0])
    for inner,s in [(False,results['spread',.2][0]),(True,results['spread',None][1]+.001)]:
        threshold,drop,residual=programs('peak',inner,slip=s)
        print('inner',inner,'slip',s,'cap',threshold+(1e-7 if inner else -1e-7),'drop',drop,'residual',residual)
