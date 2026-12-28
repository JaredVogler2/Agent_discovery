"""Exact LP characterization of bounded reweightings, evaluated in floating point."""
from analyze import np,read,score,hidden,csv,sys
from scipy.optimize import linprog
from time import perf_counter


def design(x,control):
    n=len(x)
    m=x.mean(0)
    std=x.std(0)
    scaled=(x-m)/np.where(std>1e-12,std,1)
    i,j=np.triu_indices(x.shape[1])
    if control==3:
        keep=(i//8==j//8)
        i,j=i[keep],j[keep]
    def basis(y):
        if control==1:
            return np.column_stack((np.ones(n),y))
        return np.column_stack((np.ones(n),y,y[:,i]*y[:,j]))
    A=basis(scaled)
    raw=basis(x)
    U,s,V=np.linalg.svd(A,full_matrices=False)
    rank=int((s>1e-12*s[0]).sum())
    return U[:,:rank],raw,s[0]/s[rank-1],A.shape[1]-rank


def optimize(task,y):
    Q,raw,condition,dropped=task
    n=len(y)
    # Subtract a known feasible dual polynomial to improve scaling.
    initial=Q@(Q.T@y)
    scale=max(1e-10,np.max(abs(y-initial)))
    obj=(y-initial)/scale
    sol=linprog(-obj,A_eq=Q.T,b_eq=np.zeros(Q.shape[1]),bounds=(-1,1),
                method='highs-ds',options={'primal_feasibility_tolerance':1e-8,
                                          'dual_feasibility_tolerance':1e-8})
    assert sol.success,sol.message
    delta=sol.x
    fitted=initial-Q@sol.eqlin.marginals*scale
    upper=abs(y-fitted).mean()
    lower=y@delta/n
    gap=abs(upper-lower)
    moment=max(abs(raw.T@delta))/n
    box=max(0,np.max(abs(delta))-1)
    assert max(gap,moment,box)<1e-6,(gap,moment,box)
    return lower,np.array([condition,dropped,gap,moment,box]),delta,fitted


def blocks(site):
    x,_,_,clean,_,_=read(site)
    good=clean.all(0)
    for i in range(0,400,20):
        for j in range(0,400,20):
            mask=good[i:i+20,j:j+20]
            if mask.sum()>=360:
                yield i,j,x[:,i:i+20,j:j+20][:,mask]


def fit(x):
    y=score(hidden(x,35))
    levels=[y,np.clip(y,0,1)]
    d=[a[1]-a[0] for a in levels]
    both=np.column_stack(x)
    radii=np.zeros((2,4))
    diag=np.zeros(5)
    for control in (1,3,4):
        A=design(both,control)
        for z in range(2):
            r,chk,w,f=optimize(A,d[z])
            diag=np.maximum(diag,chk)
            radii[z,control-1]=r
            if control==4 and z==0:
                witness=np.column_stack((d[z],w,f))
    for t in (0,1):
        A=design(x[t],2)
        for z in range(2):
            r,chk,_,_=optimize(A,levels[z][t])
            diag=np.maximum(diag,chk)
            radii[z,1]+=r
    violation=max(0,np.max(radii[:,2]-radii[:,0]),np.max(radii[:,2]-radii[:,1]),np.max(radii[:,3]-radii[:,2]))
    assert violation<1e-6
    return [d[0].mean(),d[1].mean(),*radii.ravel(),*diag,violation],witness


def main():
    best=-1
    with open('moments.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('site row col n J2_residual F_delta clipped_delta D1 D2 D3 D4 clip1 clip2 clip3 clip4 cond dropped gap moment box nesting'.split())
        for site in ('valley','iowa','sierra'):
            with open(site+'-cells.csv') as src:
                recs={(int(r['row']),int(r['col'])):r for r in csv.DictReader(src)
                      if r['mode']=='base' and r['width_m']=='400'}
            for i,j,x in list(blocks(site))[::4]:
                r=recs[i,j]
                errors=[float(r[t+'_F'])-float(r[t+'_C'])-float(r[t+'_J2']) for t in ('jul','sep')]
                stats,witness=fit(x)
                out.writerow([site,i,j,len(x[0]),abs(errors[1]-errors[0]),*stats])
                if stats[5]>best:
                    best=stats[5]
                    np.savetxt('witness.csv',witness,delimiter=',',header='delta,multiplier_minus_one,dual_fit',comments='')
                    loc=site,i,j
                f.flush()
    print('Largest D4',*loc,best)


if __name__=='__main__':
    main()
