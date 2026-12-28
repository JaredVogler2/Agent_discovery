"""AC3 analytical follow-up. Collocate normalized perturbation and derivative."""
from dynamics import M,K,U,np,csv,quadrature
from scan import rate_bounds
B=2

def waves(a):
    th=2*np.pi*(a%1)
    y=np.cos(th)+np.cos(2*th)
    dy=-np.sin(th)-2*np.sin(2*th)
    f=np.where(th<np.pi,4/3*(1-np.cos(2*th))**2,0.)
    df=np.where(th<np.pi,16/3*np.sin(2*th)*(1-np.cos(2*th)),0.)
    return y,dy,f,df

def perturb(z,delta,n,quad):
    nodes,weights,mat=quad
    q=np.arccos(z)/(2*np.pi)
    a0=np.array([0,q,.5,.5+q,1])
    start=np.linspace(a0[:-1],a0[1:],n,endpoint=False).T.ravel()
    dx=np.diff(np.r_[start,1])[:,None]
    a=start[:,None]+dx*nodes
    def mean(p):
        return (p*weights*dx).sum()
    def integral(p):
        ends=(p*weights*dx).sum(axis=-1)
        prim=(np.cumsum(ends)-ends)[:,None]+(p@mat)*dx
        return prim-mean(prim)
    y0,_,f0,_=waves(a)
    y1,dy,f1,df=waves(a-q)
    y=(y0+y1)/2
    f=(f0+f1)/2
    dy=dy/(2*np.sqrt(1-z*z))
    df=df/(2*np.sqrt(1-z*z))
    w,dw=np.zeros_like(y),np.zeros_like(y)
    c=B*K*U/M
    for _ in range(40):
        u=y+w
        du=dy+dw
        V=mean(u*u)
        dV=2*mean(u*du)
        C=mean(u**3)
        dC=3*mean(u*u*du)
        nw=c*integral(-2*w+delta*(V*f-u*u))
        nd=c*integral(-2*dw+delta*(dV*f+V*df-2*u*du))
        if max(abs(nw-w).max(),abs(nd-dw).max())<5e-15:
            assert abs(mean(u))<1e-11 and np.min(1+delta*u)>0
            return np.array([dV,3*dV+delta*dC,V,3*V+delta*C])
        w,dw=nw,nd
    raise RuntimeError('no convergence')

def stationary(delta,n,degree):
    quad=quadrature(degree)
    def solve(k):
        lo=-.45
        hi=-.05
        assert perturb(lo,delta,n,quad)[k]<0<perturb(hi,delta,n,quad)[k]
        for _ in range(46):
            mid=(lo+hi)/2
            if perturb(mid,delta,n,quad)[k]>0:
                hi=mid
            else:
                lo=mid
        return mid,perturb(mid,delta,n,quad)[3]
    v,pv=solve(0)
    p,pp=solve(1)
    return np.array([v,p,(p-v)/delta,(pv-pp)/delta**2])

def ceiling():
    with open('grid.csv') as f:
        items=[z for z in csv.DictReader(f) if float(z['q'])==0]
    margins=[]
    for z in items:
        spm,d,X=map(float,(z['spm'],z['d'],z['X']))
        row=np.array([[float(z[k]) for k in 'q V P A T min_node max_node'.split()]])
        lower,_=rate_bounds(row,spm,d,X,200)
        margins.append((lower[0]-60/spm*row[0,4]/M,int(z['id'])))
    print('positive margins',sum(m>0 for m,i in margins),len(items))
    print('minimum margin',*min(margins))

if __name__=='__main__':
    ceiling()
    for delta in (.08,.04,.02,.01):
        low=stationary(delta,6,5)
        high=stationary(delta,12,6)
        print(delta,*high,'max disagreement',max(abs(low-high)))
    print('relative errors',*abs(high[2:]/[-1/16,3/512]-1))
