"""Compare per-edge and common delay repairs in a closed lag domain."""
import numpy as np

def allowed(row,b,h):
    # Scalar contrast <= h on each affine segment. Retain singleton roots.
    parts=[]
    for k,(u,v) in enumerate(zip(row,row[1:]),-b):
        if min(u,v)>h:continue
        lo=k if u<=h else k+(u-h)/(u-v)
        hi=k+1 if v<=h else k+(h-u)/(v-u)
        if parts and parts[-1][1]>=lo:
            parts[-1]=(parts[-1][0],hi)
        else:
            parts.append((lo,hi))
    return parts

def overlap(sets):
    # events enter before exits at ties
    events=sorted((x,j) for seq in sets for a,b in seq for x,j in [(a,-1),(b,1)])
    best=n=0
    point=0
    for x,j in events:
        n-=j
        if n>best:
            best=n
            point=x
    assert n==0
    return best,point

def evaluate(arr,b,h,restrict=None):
    initial=arr[:,b]>h
    if restrict is not None:initial &= restrict
    sets=[allowed(r,b,h) for r in arr]
    base=[s for s,z in zip(sets,initial) if z]
    g,d=overlap(base)
    ok,at=overlap(sets)
    removable=sum(bool(x) for x in base)
    count=int(initial.sum())
    # Independently evaluate linear interpolation on a 1/128 scan grid
    grid=np.linspace(-b,b,256*b+1)
    if count:
        seen=np.array([np.interp(grid,np.arange(-b,b+1),r)<=h for r in arr[initial]])
        dense=int(seen.sum(axis=0).max())
    else:dense=0
    assert dense<=g<=removable<=count
    eps=np.min(abs(arr-h))
    return dict(I=count,L=removable,G=g,gap=removable-g,d=d,min_remaining=len(sets)-ok,at=at,
                dense=dense,nearest=eps),initial,sets

def controls():
    for rows,expected in [([[0,1,2],[2,1,0]],(2,2,1)),([[0,1,2],[0,1,2]],(2,2,2)),
                          ([[1,1,0],[2,2,2]],(2,1,1)),([[0,.5,0],[1,.5,1]],(0,0,0))]:
        r,_,_=evaluate(np.array(rows,dtype=float),1,.5)
        assert (r['I'],r['L'],r['G'])==expected
    assert allowed([1,.5,1],1,.5)==[(0,0)]
    assert overlap([[(-1,0)],[(0,1)]])[0]==2
    print('opposite, concordant, unreachable, singleton and closed-boundary checks passed')
if __name__=='__main__':controls()
