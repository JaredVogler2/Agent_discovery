"""Direct determinant scan on cold and single-jump side branches."""
import numpy as np
from numpy import cos,sin,pi
z=np.sqrt(293.15/303.15)
j=np.r_[0,80:451,1000][:,None]
def spectrum(L,D,r):
    J=L-22.5
    a=np.minimum(j,J)
    b=np.clip(j-J,0,D-J)
    local=np.where(j>J,z,1.)
    def det(freq):
        k=2*pi*freq/343000
        A=k*z*a
        B=k*(J-a)
        C=k*z*b
        E=k*(D-J-b)
        p=cos(A)*cos(B)-sin(A)*sin(B)/z
        u=sin(A)*cos(B)/z+cos(A)*sin(B)
        v=cos(C)*cos(E)-sin(C)*sin(E)/z
        w=z*sin(C)*cos(E)+cos(C)*sin(E)
        angle=k*10*local
        return (p*v-u*w)*sin(angle)+p*w*cos(angle)*(r/7.5)**2/local
    grid=np.arange(.37,3400,2.)
    s=det(grid)>0
    changes=s[:,1:]!=s[:,:-1]
    assert min(changes.sum(axis=1))>=10
    index=np.stack([np.flatnonzero(row)[:10] for row in changes])
    lo=grid[index]
    hi=lo+2
    positive=det(lo)>0
    for _ in range(44):
        m=(lo+hi)/2
        keep=(det(m)>0)==positive
        lo=np.where(keep,m,lo)
        hi=np.where(keep,hi,m)
    assert np.max(abs(det(hi)))<1e-10
    assert np.max(abs(hi[-1]*z-hi[0]))<1e-8
    ranks=[np.argmin(abs(hi[0]-i*343000/(4*L))) for i in (1,3)]
    assert ranks[0]<ranks[1]
    gap=1200*np.log2(hi[:,ranks[1]]/hi[:,ranks[0]])
    return gap[1:-1]-gap[0],np.array(ranks)+1

L=np.array([180,600])
w=np.array([.2209,.7791])
B=.1+1200*np.log2((L-5)/(L-5.2))
for D in range(620,701,20):
    for r in [4,5,6]:
        spectra,ranks=zip(*(spectrum(t,D,r) for t in L))
        X=np.array(spectra).T
        margins=(X-2*B)@w
        print(D,r,*np.ravel(ranks),round(margins.min(),7),80+margins.argmin(),
              sum(margins<=0),sum((abs(X)<=2*B).all(axis=1)))
