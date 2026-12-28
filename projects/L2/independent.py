"""Protocol-only independent L2 check, Python 3.12 + NumPy."""
import csv
from hashlib import sha256
from itertools import product
from pathlib import Path
import struct
import zlib
import numpy as np

def check_grid(rows,drop):
    n = 3*rows
    edges = [(i,j) for i in range(n) for j in range(i+1,n)
             if j-i==3 or (j-i==1 and j%3)]
    # Convert both coordinates to int to ensure no wrap or unsigned subtraction.
    C = {(i,j): (1 if rows==2 or j-i==1 else 1+(i+j)%2) for i,j in edges}
    D = {e: (drop if rows==2 else (e[0]+2*e[1])%(C[e]+1)) for e in edges}
    intervals = [(0,0),(0,2),(2,2)] if rows==3 else [(i,j) for i in range(3) for j in range(i,3)]
    lo,hi = np.array(list(product(intervals,repeat=n)),dtype=np.int16).transpose(2,0,1)
    z = np.array(list(product(range(3),repeat=n)),dtype=np.int16)
    valid = np.ones(len(z),dtype=bool)
    for i,j in edges:
        valid &= abs(z[:,i]-z[:,j])<=C[i,j]
    z = z[valid]
    def routes(h):
        # Floyd–Warshall Boolean closure with extra source set row.
        conn = np.broadcast_to(np.eye(n,dtype=bool),(len(h),n,n)).copy()
        for (i,j),d in D.items():
            conn[:,i,j] = h[:,i]-h[:,j]>=d
            conn[:,j,i] = h[:,j]-h[:,i]>=d
        for k in range(n):
            conn |= conn[:,:,k,None] & conn[:,None,k,:]
        return np.concatenate((conn,(conn[:,0]|conn[:,-1])[:,None,:]),axis=1)
    best = np.full((len(lo),n+1,n),-1,dtype=np.int16)
    lower = np.full_like(lo,3)
    upper = np.full_like(hi,-1)
    fixed = np.zeros(len(lo),dtype=bool)
    for h,conn in zip(z,routes(z)):
        ok = np.all((lo<=h)&(h<=hi),axis=1)
        best[ok] = np.maximum(best[ok],np.where(conn,h,-1))
        lower[ok] = np.minimum(lower[ok],h)
        upper[ok] = np.maximum(upper[ok],h)
        if rows==2 and np.all(np.diff(h[[0,1,2,5,4,3]])<=0):
            fixed |= ok
    # Synthetic tight intervals obtained solely from enumerated feasible surfaces.
    keep = lower[:,0]<=2
    print(rows,drop,'feasible',int(keep.sum()),'inconsistent',int((~keep).sum()))
    lo,hi,lower,upper,best,fixed = [x[keep] for x in (lo,hi,lower,upper,best,fixed)]
    if rows==2 and drop==0:
        a,b = lower[:,0],upper[:,0]
        possible = a<=b
        for i in (1,2,5,4,3):
            a,b = np.maximum(a-1,lower[:,i]),np.minimum(b,upper[:,i])
            possible &= a<=b
        assert np.all(~fixed|possible)
        bad = np.flatnonzero(possible&~fixed)
        print('path failures',len(bad))
    initial = np.eye(n,dtype=bool)
    initial = np.vstack((initial,initial[0]|initial[-1]))
    for l,u in [(lo,hi),(lower,upper)]:
        label = np.where(initial,u[:,None,:],-1)
        for _ in range(n-1):
            prev = label.copy()
            for (i,j),d in D.items():
                for x,y in ((i,j),(j,i)):
                    offer = np.minimum(prev[:,:,x]-d,u[:,None,y])
                    label[:,:,y] = np.maximum(label[:,:,y],np.where(offer>=l[:,None,y],offer,-1))
        assert np.all(label>=best)
        print('overestimates union / heights including absent',
              int(((label>=0)&(best<0)).any(axis=2).sum()),int((label>best).any(axis=2).sum()))
    assert np.array_equal(best,label)
    joint = np.where(label<0,lower[:,None,:],label)
    for (i,j),c in C.items():
        assert np.all(abs(joint[:,:,i]-joint[:,:,j])<=c)
    for s in range(n+1):
        assert np.array_equal(routes(joint[:,s])[:,s],label[:,s]>=0)

def raster():
    base = Path(__file__).parent
    blocks = []
    for r in csv.DictReader((base/'tiles.csv').open()):
        data = zlib.decompress((base/(r['key']+'.z')).read_bytes())
        assert sha256(data).hexdigest()==r['height_sha256']
        blocks.append(np.array(struct.unpack('<65536i',data)).reshape(8,32,8,32)
                      .transpose(0,2,1,3).reshape(64,32,32))
    h = np.concatenate(blocks)
    def relax(x,d):
        y = x.copy()
        y[:,1:] = np.maximum(y[:,1:],x[:,:-1]-d)
        y[:,:-1] = np.maximum(y[:,:-1],x[:,1:]-d)
        y[:,:,1:] = np.maximum(y[:,:,1:],x[:,:,:-1]-d)
        y[:,:,:-1] = np.maximum(y[:,:,:-1],x[:,:,1:]-d)
        return y
    def propagate(x,d,lo,hi):
        while True:
            y = np.minimum(relax(x,d),hi)
            y = np.where(y>=lo,y,-10**9)
            if np.array_equal(y,x):
                return y
            x = y
    def flow(l,u,d):
        x = np.full_like(l,-10**9)
        x[:,16,16] = u[:,16,16]
        return propagate(x,d,l,u)
    def count(x):
        return np.count_nonzero(x>-10**9,axis=(1,2))
    for c in [3,10,30]:
        upper = -propagate(-h,c*256,-10**8,10**8)
        lower = propagate(h,c*256,-10**8,10**8)
        exact = (h==lower).all(axis=(1,2))
        for e,d in product([3,10],[0,1]):
            lo,hi = lower-e*256,upper+e*256
            ok = (lo<=hi).all(axis=(1,2))
            a = flow(h[ok]-e*256,h[ok]+e*256,d*256)
            b = flow(lo[ok],hi[ok],d*256)
            assert np.all(a>=b)
            joint = np.maximum(lo[ok],b)
            assert np.array_equal(joint,relax(joint,c*256))
            assert np.array_equal(flow(joint,joint,d*256),b)
            print('C,e,D,n,naive,tight,strict,exact_n,exact_sum',c,e,d,ok.sum(),
                  count(a).sum(),count(b).sum(),(count(a)>count(b)).sum(),
                  exact.sum(),count(flow(h[exact],h[exact],d*256)).sum())

for rows,drop in [(2,0),(2,1),(3,None)]:
    check_grid(rows,drop)
raster()
