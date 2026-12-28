"""Registered periodic-cell, finite-displacement and localization controls."""
from fractions import Fraction as Q
from scipy.sparse.linalg import eigsh
from threadpoolctl import threadpool_limits
from lattice import matrices,geometry,directions,sizes,mode,g0,g1,np,write

def energy(nbr,u,g):
    """Energy relative to the undeformed vacancy, with the flat cutoff checked."""
    r=directions+u[nbr]-u[:,None,:]
    s=(r*r).sum(axis=2)
    present=nbr>=0
    assert max(s[present])<1.21
    assert np.sqrt(3)-2*np.max(np.linalg.norm(u,axis=1))>1.4
    q=(r*present[:,:,None]).sum(axis=1)
    p=(r*(s*present)[:,:,None]).sum(axis=1)
    c=(q[:,0]*p[:,1]-q[:,1]*p[:,0])**2
    return ((s[present]-1)**2).sum()/16+(-.5*g*c+.25*c*c).sum()

def distances(pts,n):
    d=np.full(len(pts),2*n)
    for a in [-n,0,n]:
        for b in [-n,0,n]:
            x,y=(pts+[a,b]).T
            d=np.minimum(d,np.maximum.reduce([abs(x),abs(y),abs(x+y)]))
    return d

def main():
    checks=[]
    spectra=[]
    tests=[]
    field=[]
    modes=[]
    for n in sizes:
        H,D,Z,derror,cerror=matrices(n)
        B=D.T@D
        v=mode(Z)
        pts,nbr,shell=geometry(n)
        dist=distances(pts,n)
        assert sorted(np.nonzero(dist==1)[0])==sorted(shell)
        assert (dist<=2).sum()==18
        translation=np.tile(np.eye(2),(len(pts),1))
        t=max(np.max(abs((H-g*B)@translation)) for g in [g0,g1,1/18])
        residual=np.linalg.norm((H-B/18)@v)
        assert max(t,residual)<1e-8
        checks.append([n,derror,cerror,t,residual])
        for g in [g0,g1]:
            expected=4.5*(1-18*g)
            assert abs(v@((H-g*B)@v)-expected)<1e-8
            for step in [1e-2,1e-3,1e-4]:
                energies=[energy(nbr,(s*step*v).reshape(-1,2),g) for s in [-1,0,1]]
                curvature=(energies[2]+energies[0]-2*energies[1])/step**2
                assert curvature*expected>0
                if step==1e-4:assert abs(curvature-expected)<1e-5
                tests.append([n,g,step,*energies,expected,curvature,abs(curvature-expected)])
        if n<=16:
            for denom in (0,20,18,16,15,12,9,8,6,5):
                g=Q(1,denom) if denom else Q(0)
                eig=np.linalg.eigvalsh((H-float(g)*B).toarray())
                w=[g*x for x in (6,9,9,15,15,18)]
                neg=np.count_nonzero(eig< -1e-8)
                zero=np.count_nonzero(abs(eig)<=1e-8)
                assert neg==sum(z>1 for z in w) and zero==2+w.count(1)
                spectra.append([n,g,neg,zero,eig[0],eig[neg+zero]])
        G=H-g1*B
        w,V=eigsh(G,k=1,which='SA',tol=1e-13,v0=v)
        x=V[:,0]
        if v@x<0:x=-x
        assert w[0]<0 and abs(x@x-1)<1e-10
        quality=np.linalg.norm(G@x-w[0]*x)
        assert quality<1e-8
        mass=(x.reshape(-1,2)**2).sum(axis=1)
        stats=[n,w[0],quality,mass[dist==1].sum(),mass[dist<=2].sum(),mass@mass,(x@v)**2]
        field.append(stats)
        print('size eigenvalue residual ring two_rings IPR overlap',*stats,flush=True)
        for i,(a,b) in enumerate(pts):
            modes.append([n,a,b,dist[i],x[2*i],x[2*i+1]])
    write('checks','n D_error Gram_error translation_error critical_residual',checks)
    write('deriv2','n gamma step negative zero positive expected observed error',tests)
    write('spectra','n gamma negative zero smallest first_positive',spectra)
    write('localization','n eigenvalue residual ring two_rings ipr overlap',field)
    write('modes','n i j radius ux uy',modes)
    print('convergence eigenvalue ring errors',*[abs(field[-1][i]-field[-2][i]) for i in (1,3)])
    print('ring prediction',field[-1][3]>.80)

if __name__=='__main__':
    with threadpool_limits(limits=1):main()
