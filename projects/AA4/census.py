import csv,gzip,io
import numpy as np
from itertools import product
from contact import widths,transitions,lock


def features(T,k,l):
    own=widths(k)
    across=widths(l)
    pairs=across+np.roll(across,-1)-2
    weights=[]
    active=np.zeros(len(T),dtype=np.int64)
    for q in range(3):
        W=T[:,:,pairs==q].sum(axis=2)
        weights.append(W@own)
        for j in range(2):
            active |= ((W@(own==j+1))>0).astype(np.int64)<<(2*q+j)
    return np.array(weights).T,active


def word(arr):
    return ''.join(map(str,arr.ravel()))


def main():
    raw=gzip.open('cells.txt.gz','rb').read()
    X=np.frombuffer(raw,dtype=np.uint8).reshape(-1,37)[:,:36]-48
    X=X.reshape(-1,6,6).astype(np.int8)
    assert (X.sum(axis=1)==3).all() and (X.sum(axis=2)==3).all()
    T=transitions(X)
    U=transitions(X.transpose(0,2,1))
    best=None
    with open('layouts.csv','w') as f,io.StringIO() as g:
        out=csv.writer(f,lineterminator='\n')
        groups=csv.writer(g,lineterminator='\n')
        header='k l signature size min_deg max_deg min_word max_word'.split()
        out.writerow('k l cells groups differing_groups differing_cells max_gap_deg'.split())
        groups.writerow(header)
        for k,l in product((1,2,3),repeat=2):
            w,a=features(T,k,l)
            v,b=features(U,l,k)
            masks=a|b
            limits=np.array([lock(k,l,m)[0] for m in range(64)])[masks]
            sig=np.column_stack((w,v))
            key=sig@(50**np.arange(5,-1,-1))
            order=np.argsort(key,kind='stable')
            boundaries=np.flatnonzero(np.diff(key[order]))+1
            nall=nvar=cvar=0
            maxgap=0.
            for block in np.split(order,boundaries):
                signature=tuple(int(i) for i in sig[block[0]])
                lo=block[np.argmin(limits[block])]
                hi=block[np.argmax(limits[block])]
                gap=limits[hi]-limits[lo]
                summary=(k,l,'-'.join(map(str,signature)),len(block),limits[lo],limits[hi],word(X[lo]),word(X[hi]))
                groups.writerow(summary)
                nall+=1
                if gap>1e-9:
                    nvar+=1
                    cvar+=len(block)
                    maxgap=max(maxgap,gap)
                if best is None or gap>best[0]+1e-9:
                    best=gap,summary
            out.writerow([k,l,len(X),nall,nvar,cvar,maxgap])
        with open('groups.csv.gz','wb') as archive:
            archive.write(gzip.compress(g.getvalue().encode(),mtime=0,compresslevel=6))
    with open('pair.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(header)
        out.writerow(best[1])


if __name__=='__main__':
    main()
