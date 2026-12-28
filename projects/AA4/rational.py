"""Exhaustive ratio check. Compress identical switch-count vectors before grouping."""
from fractions import Fraction
from itertools import product
import gzip,csv
import numpy as np
from mpmath import mp
from contact import lock,widths,transitions
from census import word
mp.dps=55

def signature(Z,k,l):
    own=widths(k)
    across=widths(l)
    kind=across+np.roll(across,-1)-2
    return np.column_stack([(Z[:,:,kind==q].sum(axis=2))@(own==w) for q,w in product(range(3),(1,2))])


def verify(k,l,m,ratio):
    r=mp.mpf(ratio.numerator)/ratio.denominator
    q=[mp.mpf('.25'),(1+r)/8,r/4]
    vals=[mp.acos(q[2 if min(k,l)==1 else 1])]
    b=mp.mpf('.92')
    for j in range(6):
        if m>>j&1:
            w=(r if j%2 else mp.mpf(1))/4
            vals.append(mp.acos(q[j//2]/mp.sqrt(b*b+w*w))-mp.atan(w/b))
    return min(vals)*180/mp.pi


def ratios():
    return sorted({Fraction(p,d) for p in range(1,25) for d in range(1,13) if d<=p<=2.5*d})


def main():
    X=np.frombuffer(gzip.open('cells.txt.gz','rb').read(),dtype=np.uint8).reshape(-1,37)[:,:36]
    X=(X-48).reshape(-1,6,6).astype(np.int8)
    T=transitions(X)
    U=transitions(X.transpose(0,2,1))
    with open('rational.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('k l ratio classes distinct_histograms collisions gaps max_deg signature lo_word hi_word'.split())
        for k,l in product(range(1,4),repeat=2):
            raw=np.column_stack([signature(T,k,l),signature(U,l,k)])
            assert np.max(raw[:,::2])<=24 and np.max(raw[:,1::2])<=12
            _,idx=np.unique(raw@(1<<np.arange(0,60,5)),return_index=True)
            idx=np.sort(idx)
            R=raw[idx]
            masks=((R[:,:6]+R[:,6:])>0)@(1<<np.arange(6))
            for r in ratios():
                if r==1:
                    # Equal widths collapse the gap categories.
                    weighted=R.reshape(-1,2,6).sum(axis=2)
                else:
                    weighted=R[:,::2]*r.denominator+R[:,1::2]*r.numerator
                key=weighted@(577**np.arange(weighted.shape[1]-1,-1,-1))
                codes,labels,multiplicity=np.unique(key,return_inverse=True,return_counts=True)
                hi=np.full(len(codes),-np.inf)
                lo=-hi
                angles=np.array([lock(k,l,j,r=float(r))[0] for j in range(64)])[masks]
                np.maximum.at(hi,labels,angles)
                np.minimum.at(lo,labels,angles)
                gaps=hi-lo
                separated=gaps>1e-9
                best=max(gaps)
                choice=['','','']
                if best>1e-9:
                    group=np.flatnonzero(gaps>=best-1e-9)[0]
                    a=np.flatnonzero((labels==group)&(angles==lo[group]))[0]
                    b=np.flatnonzero((labels==group)&(angles==hi[group]))[0]
                    choice=['-'.join(map(str,weighted[a])),word(X[idx[a]]),word(X[idx[b]])]
                # Verify the entire angular ordering up to roundoff at higher precision.
                exact={int(m):verify(k,l,int(m),r) for m in np.unique(masks)}
                for m,v in exact.items():
                    assert abs(v-lock(k,l,m,r=float(r))[0])<1e-11
                for p,v in exact.items():
                    for q,u in exact.items():
                        assert abs(u-v)<mp.mpf('1e-42') or abs(u-v)>mp.mpf('1e-8')
                out.writerow([k,l,str(r),len(codes),len(idx),sum(multiplicity>1),sum(separated),best,*choice])


if __name__=='__main__':
    main()
