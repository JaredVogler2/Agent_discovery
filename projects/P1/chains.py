"""Post-primary tests of open vacancy chains on periodic triangular lattices."""
import numpy as np
from itertools import product
from scipy.sparse import coo_matrix,csr_matrix,kron,eye
from scipy.sparse.linalg import eigsh
from threadpoolctl import threadpool_limits
from math import sqrt
from lattice import B,steps,directions,write
from differentiate import full,err

LIMIT=15+3*sqrt(2)
dirs=[(3,0),(2,1),(4,0),(3,1)]
ring=12*np.eye(6)-3*(np.roll(np.eye(6),1,axis=1)+np.roll(np.eye(6),-1,axis=1))

def theory(k,d):
    M=kron(eye(k),csr_matrix(ring),format='csr')
    if d==(2,1):
        x=6*np.arange(k-1)
        A=coo_matrix((np.full(k-1,3.),(x,x+9)),shape=M.shape)
        M=M+A+A.T
    return M

def assemble(n,k,d):
    holes=np.arange(k)[:,None]*np.array(d)
    mask=np.ones((n,n),bool)
    mask[tuple(holes.T)]=False
    pts=np.argwhere(mask)
    idx=np.full((n,n),-1)
    idx[mask]=np.arange(len(pts))
    pairs=(pts[:,None,:]+steps)%n
    nbr=idx[pairs[:,:,0],pairs[:,:,1]]
    assert np.max((nbr<0).sum(axis=1))==1
    i,a=np.nonzero(nbr[:,:3]>=0)
    j=nbr[i,a]
    assert len(i)==3*n*n-6*k
    dim=len(pts)*2
    S=coo_matrix((np.hstack([-directions[a],directions[a]]).ravel(),
                  (np.arange(len(i)).repeat(4),np.stack([2*i,2*i+1,2*j,2*j+1],axis=1).ravel())),
                 shape=(len(i),dim)).tocsr()
    H=S.T@S
    Z=np.zeros((dim,6*k))
    D=np.zeros((6*k,dim))
    for s,(u,v) in enumerate((holes[:,None,:]+steps).reshape(-1,2)%n):
        t=idx[u,v]
        ids=nbr[t]
        x=directions[ids>=0]
        q=x.sum(axis=0)
        p=np.sum((x*x).sum(axis=1)[:,None]*x,axis=0)
        radial=directions[s%6]
        assert t>=0 and err(q-radial)<1e-10
        Z[2*t:2*t+2,s]=[2*radial[1],-2*radial[0]]
        for j,a in zip(ids[ids>=0],x):
            w=np.array([p[1],-p[0]])+(np.eye(2)*(a@a)+2*np.outer(a,a))@[-q[1],q[0]]
            D[s,2*t:2*t+2]-=w
            D[s,2*j:2*j+2]+=w
    return pts@B,H,csr_matrix(Z),csr_matrix(D)

def main():
    geometry=[]
    small=[]
    affine=[]
    for d,k in product(dirs,[1,2,3,4,6,8,12]):
        for n in [4*k+8,4*k+12]:
            pos,H,Z,D=assemble(n,k,d)
            C=(Z.T@H@Z).toarray()
            diff=err((D-Z.T@H).toarray())
            gap=err(C-theory(k,d).toarray())
            assert max(diff,gap)<1e-8
            w,V=np.linalg.eigh(C)
            l=w[-1]
            u=Z@V[:,-1]
            u/=np.linalg.norm(u)
            R=D.T@D
            res=np.linalg.norm((H-R/l)@u)
            assert res<1e-8
            if d!=(2,1):assert abs(l-18)<1e-8
            if d==(2,1) and k==2:
                secular=(1/(l-6)+2/(l-9)+2/(l-15)+1/(l-18))/2
                assert abs(secular-1)<1e-8 and 18.5<l<19
            geometry.append([*d,k,n,diff,gap,res,l])
            if n!=4*k+8:continue
            for g in [2/37,1/19]:
                Q=H-g*R
                value=u@(Q@u)
                pred=np.count_nonzero(g*w>1+1e-8)
                assert abs(value-(l/4)*(1-g*l))<1e-8
                assert (value<0)==bool(pred)
                neg=zero=lowest=''
                if k<=3:
                    e=np.linalg.eigvalsh(Q.toarray())
                    neg=np.count_nonzero(e< -1e-8)
                    zero=np.count_nonzero(abs(e)<=1e-8)
                    lowest=e[0]
                    assert neg==pred and zero==2+np.count_nonzero(abs(g*w-1)<=1e-8)
                if k<=2:assert bool(pred)==(d==(2,1) and k==2 and g==2/37)
                if k==8 and g==1/19:assert bool(pred)==(d==(2,1))
                small.append([*d,k,n,g,pred,value,neg,zero,lowest])
            if k==2:
                for name,F in [('identity',np.eye(2)),('shear',np.array([[1,.04],[0,1.]]))]:
                    x,v,A=full(pos@F.T,n*B@F.T,0)
                    y,w,G=full(pos@F.T,n*B@F.T,1/19)
                    assert max(err(x-y),err(v-w))<1e-8
                    check=''
                    if name=='identity':
                        check=max(err(A-H.toarray()),err(G-(H-R/19).toarray()))
                        assert check<1e-8
                    affine.append([*d,name,err(x-y),err(v-w),check])
    write('geometry','a b vacancies n derivative_error matrix_error mode_residual largest',geometry)
    write('inertia','a b vacancies n gamma predicted_negative critical_direction_curvature full_negative full_zero full_smallest',small)
    write('paired','a b transform energy_error gradient_error identity_Hessian_error',affine)
    previous=0
    seq=[]
    for k in [*range(1,65),128,256,512]:
        M=theory(k,(2,1))
        seed=np.kron((-1.)**np.arange(k),[sqrt(2),-1,1,-sqrt(2),1,-1])
        seed/=np.linalg.norm(seed)
        ray=seed@(M@seed)
        expected=LIMIT-1.5/k
        assert abs(ray-expected)<1e-8
        w,u=eigsh(M,k=1,which='LA',v0=seed,tol=1e-13,maxiter=10000)
        l=w[0]
        residual=np.linalg.norm(M@u[:,0]-l*u[:,0])
        assert residual<1e-8 and previous<l<LIMIT and l>=ray-1e-8
        seq.append([k,l,1/l,ray,residual,int(l>19)])
        previous=l
    write('chain','vacancies largest critical_gamma trial_quotient residual unstable_at_1_over_19',seq)
    print('verified geometry cases',len(geometry),'full spectra',sum(r[-1]!='' for r in small))
    print('first unstable',next(r for r in seq if r[-1]))
    print('last',seq[-1],'limit',LIMIT)

if __name__=='__main__':
    with threadpool_limits(limits=1):main()
