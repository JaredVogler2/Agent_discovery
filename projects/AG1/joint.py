"""Continuous two-face contrasts via four arc moment matrices."""
import csv
from itertools import combinations
from collections import Counter
import numpy as np
import clarabel as cone
from scipy.sparse import csc_matrix
from moments import chord
from qc import panel
from numpy.linalg import norm,eigvalsh

def matrix(v):
    m,x,y,a,b=v
    return np.array([[m,x,y],[x,(m+a)/2,b/2],[y,b/2,(m-a)/2]])

def unit(theta):
    return np.array([np.cos(theta),np.sin(theta)])

def pack(H):
    r=np.sqrt(2)
    return np.array([H[0,0],r*H[0,1],H[1,1],r*H[0,2],r*H[1,2],H[2,2]])

def unpack(v):
    m,x,a,y,b,d=v
    H=np.diag([m,a,d])
    H[0,1],H[0,2],H[1,2]=np.array([x,y,b])/np.sqrt(2)
    return H+np.triu(H,1).T

def arc_atoms(H,end):
    if H[0,0]<=1e-12:
        return []
    if eigvalsh(H)[0]<=1e-13:
        return chord(H)
    w=1/(end@np.linalg.solve(H,end))
    return [(w,end)]+chord(H-w*np.outer(end,end))

def setup(N,J):
    normals=np.deg2rad([N,J])
    cuts=np.sort((normals[:,None]+[np.pi/2,-np.pi/2]).ravel()%(2*np.pi))
    A=np.zeros((41,20))
    A[:5,:]=np.tile(np.eye(5),4)
    q=np.zeros(20)
    cones=[cone.ZeroConeT(5)]
    ends=[]
    for i,(l,r) in enumerate(zip(cuts,np.r_[cuts[1:],cuts[0]+2*np.pi])):
        psi=(l+r)/2
        arc=np.r_[-np.cos((r-l)/2),unit(psi)]
        ends.append(np.r_[1.,unit(l)])
        base=5+9*i
        for j,z in enumerate(np.eye(5)):
            H=matrix(z)
            A[base:base+9,5*i+j]=-np.r_[pack(H),H@arc]
        cones.extend([cone.PSDTriangleConeT(3),cone.SecondOrderConeT(3)])
        q[5*i+1:5*i+3]=sum(sign*unit(t) for sign,t in zip([1,-1],normals) if np.cos(t-psi)>0)
    return A,q,ends,cones,normals

def bound(model,m,sign):
    A,q,ends,cones,normals=model
    b=np.r_[m,np.zeros(36)]
    settings=cone.DefaultSettings()
    settings.verbose=False
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=1e-10
    settings.chordal_decomposition_enable=False
    solver=cone.DefaultSolver(csc_matrix((20,20)),q*sign,csc_matrix(A),b,cones,settings)
    ans=solver.solve()
    lam=np.array(ans.z)
    witnesses=[]
    for i,end in enumerate(ends):
        j=5+i*9
        H=unpack(lam[j:j+6])
        lam[j:j+6]=pack(H+np.eye(3)*max(0.,1e-13-eigvalsh(H)[0]))
        lam[j+6]=max(lam[j+6],norm(lam[j+7:j+9])+1e-13)
        witnesses+=arc_atoms(matrix(ans.x[5*i:5*i+5]),end)
    residual=(q*sign+A.T@lam).reshape(4,5)
    # The norm of each arc's moment vector is at most sqrt(3)*arc mass.
    dual=-b@lam-np.sqrt(3)*max(norm(row) for row in residual)
    val=q@ans.x
    err=abs(sum(p*np.outer(v,v) for p,v in witnesses)-matrix(m)).max()
    flux=sum(p*(max(0,v[1:]@unit(normals[0]))-max(0,v[1:]@unit(normals[1])))
             for p,v in witnesses)
    return val,val*sign-dual,max(err,abs(flux-val)),str(ans.status)

def run():
    with open('power.csv') as f:
        single={(int(z['idx']),int(z['normal'])):np.array([float(z[k]) for k in ('lo','mem','hi')])
                for z in csv.DictReader(f) if z['scenario']=='base'}
    panel_data=list(panel())
    stats=[]
    status=Counter()
    errs=[]
    with open('joint.csv','w') as f,open('joint_bands.csv','w') as g:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('idx N J marginal_low lo mem hi marginal_high ratio'.split())
        bands=csv.writer(g,lineterminator='\n')
        bands.writerow('idx N J bin lo hi dualgap atomerr low_status high_status'.split())
        for N,J in combinations([180,225,270,315],2):
            model=setup(N,J)
            for idx,t,r,ok,details,valid in panel_data:
                if not ok:
                    continue
                L,U=0.,0.
                for j,m1,m2,W in valid:
                    m=np.array([1.,m1.real,m1.imag,m2.real,m2.imag])
                    lo,hi=[bound(model,m,s) for s in (1,-1)]
                    L+=lo[0]*W
                    U+=hi[0]*W
                    gaps=np.max([lo[1:3],hi[1:3]],axis=0)
                    errs.append(gaps)
                    status.update([lo[3],hi[3]])
                    bands.writerow([idx,N,J,j,lo[0],hi[0],*gaps,lo[3],hi[3]])
                total=sum(z[-1] for z in valid)
                L/=total
                U/=total
                a,b,c=single[idx,N]-single[idx,J][::-1]
                ratio=(U-L)/(c-a)
                out.writerow([idx,N,J,a,L,b,U,c,ratio])
                stats.append([a,L,b,U,c,ratio])
    a,L,b,U,c,ratio=np.array(stats).T
    print('status',status)
    print('max gaps, errors',np.max(errs,axis=0),'over threshold',np.sum(np.array(errs)>1e-6,axis=0))
    print('max nesting error',max(0,max(a-L),max(L-b),max(b-U),max(U-c)))
    overlap=(a<=0)&(c>=0)
    print('marginal overlaps',sum(overlap),'joint both signs',sum((L<0)&(U>0)),
          'overlap resolved at .001',sum(overlap&(np.maximum(L,-U)>=.001)))
    print('width ratio min median max',min(ratio),np.median(ratio),max(ratio))
    print('selected overlap rows',np.array(stats)[overlap])

if __name__=='__main__':
    run()
