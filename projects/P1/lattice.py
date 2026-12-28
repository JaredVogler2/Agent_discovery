"""Geometry, stretch operator and linearized moments at the identity."""
import csv
from itertools import product
from math import sqrt
import numpy as np
from scipy.sparse import coo_matrix

B=np.array([[1.,0.],[.5,sqrt(3)/2]]) # row basis
steps=np.array([[1,0],[0,1],[-1,1],[-1,0],[0,-1],[1,-1]])
directions=steps@B
sizes=[6,8,12,16,24,32,48,64]
g0,g1=0.,1/16

def write(path,header,rows):
    with open(path+'.csv','w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([header.split(),*rows])

def geometry(n,hole=True):
    pts=np.array(list(product(range(n),repeat=2)))[int(hole):]
    index={tuple(v):i for i,v in enumerate(pts)}
    nbr=np.array([[index.get(tuple(w),-1) for w in (v+steps)%n] for v in pts])
    shell=np.array([index[tuple(v)] for v in steps%n])
    assert (nbr<0).sum()==6*hole
    return pts,nbr,shell

def matrices(n):
    pts,nbr,shell=geometry(n)
    i,k=np.nonzero(nbr[:,:3]>=0)
    j=nbr[i,k]
    assert len(i)==3*n*n-6
    d=2*len(pts)
    S=coo_matrix((np.hstack([-directions[k],directions[k]]).ravel(),
                  (np.arange(len(i)).repeat(4),np.stack([2*i,2*i+1,2*j,2*j+1],axis=1).ravel())),
                 shape=(len(i),d)).tocsr()
    H=(S.T@S).tocsr()
    Z=np.zeros((d,6))
    D=np.zeros((6,d))
    for z,i in enumerate(shell):
        Z[2*i:2*i+2,z]=[2*directions[z,1],-2*directions[z,0]]
        r=directions[nbr[i]>=0]
        q=r.sum(axis=0)
        p=np.sum(r*np.sum(r*r,axis=1)[:,None],axis=0)
        for j,a in zip(nbr[i][nbr[i]>=0],r):
            # Gradient of det(q,p) in this bond vector, via both arguments.
            w=np.array([p[1],-p[0]])+(np.eye(2)*(a@a)+2*np.outer(a,a))@[-q[1],q[0]]
            D[z,2*j:2*j+2]+=w
            D[z,2*i:2*i+2]-=w
    derror=np.max(abs((H@Z).T-D))
    C=Z.T@(H@Z)
    expected=np.diag(np.full(6,12.))
    expected-=3*(np.roll(np.eye(6),1,axis=0)+np.roll(np.eye(6),-1,axis=0))
    cerror=np.max(abs(C-expected))
    assert max(derror,cerror)<1e-8
    return H,coo_matrix(D).tocsr(),Z,derror,cerror

def mode(Z):
    x=Z@np.array([1,-1,1,-1,1,-1])
    return x/np.linalg.norm(x)
