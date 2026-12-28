"""Direct second-order forward differentiation on all periodic pairs in a small cell."""
import numpy as np
from itertools import product
from math import sin,cos,pi
from lattice import geometry,matrices,B,g0,g1,write

class Jet:
    def __init__(self,x,v,H):
        self.x,self.v,self.H=x,v,H
    def __add__(self,y):
        if isinstance(y,Jet):return Jet(self.x+y.x,self.v+y.v,self.H+y.H)
        return Jet(self.x+y,self.v,self.H)
    __radd__=__add__
    def __mul__(self,y):
        if not isinstance(y,Jet):return Jet(self.x*y,self.v*y,self.H*y)
        cross=np.outer(self.v,y.v)
        return Jet(self.x*y.x,self.x*y.v+self.v*y.x,self.x*y.H+self.H*y.x+cross+cross.T)
    __rmul__=__mul__
    def __neg__(self):return self*(-1)
    def __sub__(self,y):return self+(-y)

def full(pts,cell,gamma):
    d=len(pts)*2
    E=np.zeros(len(pts))
    grad=np.zeros(d)
    H=np.zeros((d,d))
    # Representatives use the unit cell with at most 0.01 site displacement.
    shifts=np.array(list(product(range(-2,3),repeat=2)))@cell
    assert np.linalg.svd(cell,compute_uv=False).min()>3.9
    for i,p in enumerate(pts):
        r=pts[:,None,:]-p+shifts[None,:,:]
        norms=np.linalg.norm(r,axis=2)
        assert np.all((norms<1.1)|(norms>1.4))
        j,k=np.nonzero((norms>1e-9)&(norms<1.1))
        assert 5<=len(j)<=6 and len(set(j))==len(j)
        idx=(np.array([i,*j])[:,None]*2+[0,1]).ravel()
        eye=np.eye(len(idx))
        zeros=np.zeros_like(eye)
        qx=qy=px=py=pair=0
        for a,(x0,y0) in enumerate(r[j,k],1):
            x=Jet(x0,eye[2*a]-eye[0],zeros)
            y=Jet(y0,eye[2*a+1]-eye[1],zeros)
            s=x*x+y*y
            pair+=(s-1)*(s-1)*(1/16)-.5 # each pair visited twice
            qx+=x
            qy+=y
            px+=s*x
            py+=s*y
        chi=qx*py-qy*px
        c=chi*chi
        e=pair+c*(-gamma/2)+c*c*.25
        E[i]=e.x
        grad[idx]+=e.v
        H[np.ix_(idx,idx)]+=e.H
    return E,grad,H

def rotation(a):
    return np.array([[cos(a),-sin(a)],[sin(a),cos(a)]])

def err(x):
    return np.max(np.abs(x))

def main():
    I=np.eye(2)
    M=np.diag([1.,-1.])
    maps={'identity':I,'compress':.97*I,'expand':1.03*I,'shear':np.array([[1,.04],[0,1.]]),
          'stretch':np.diag([1.04,.97]),'rotate':rotation(.37),'reflect':M}
    rows=[]
    rng=np.random.Generator(np.random.PCG64(1407))
    for hole in (False,True):
        pts=geometry(6,hole)[0]@B
        for name,F in maps.items():
            sv=np.linalg.svd(F,compute_uv=False)
            assert max(abs(sv-1))<.05
            outputs=[full(pts@F.T,6*B@F.T,g) for g in [g0,g1]]
            d=[err(x-y) for x,y in zip(*outputs)]
            assert max(d[:2])<1e-8
            if not hole:assert d[2]<1e-8
            if name=='identity':
                assert all(err(v)<1e-8 for _,v,_ in outputs)
                if hole:
                    H,D=matrices(6)[:2]
                    for g,(_,_,raw) in zip([g0,g1],outputs):
                        value=err(raw-(H-g*(D.T@D)).toarray())
                        assert value<1e-8
                        rows.append(['formula',int(hole),name,g,0,0,value])
            rows.append(['affine',int(hole),name,'both',*d])
        perturbed=pts+rng.uniform(-.007,.007,pts.shape)
        perm=rng.permutation(len(pts))
        transforms=[('rotate60',rotation(pi/3)),('mirror',M),('translate',I),('permute',I)]
        for g in [g0,g1]:
            E,v,H=full(perturbed,6*B,g)
            for name,O in transforms:
                order=perm if name=='permute' else np.arange(len(pts))
                shift=np.array([1.7,-2.3]) if name=='translate' else np.zeros(2)
                A=np.kron(np.eye(len(pts))[order],O)
                e,u,h=full(perturbed[order]@O.T+shift,6*B@O.T,g)
                d=[err(e-E[order]),err(u-A@v),err(h-A@H@A.T)]
                assert max(d)<1e-8
                rows.append(['symmetry',int(hole),name,g,*d])
    write('derivatives','test vacancy transform gamma site_energy_error gradient_error Hessian_difference',rows)
    print('direct derivative tests',len(rows))

if __name__=='__main__':main()
