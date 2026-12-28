"""Deterministic directional crossdating of short width series."""
import csv,sys
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as windows

def sign(v):return np.sign(np.diff(v))
def winner(score):
    inds=np.flatnonzero(score==score.max())
    return int(inds[0])-14 if len(inds)==1 else 'tie'

def assess(target,ref,groups):
    m=len(target)-1
    scores=windows(ref,m,axis=1)[:,1:30,:]@sign(target)
    total=scores.sum(axis=0)
    w=winner(total)
    if w=='tie':return ('tie',0,0,0)
    idx=w+14
    rival=np.arange(29)!=idx
    gaps=scores[:,[idx]]-scores[:,rival]
    margin=gaps.sum(axis=0)
    drop=np.cumsum(np.sort(gaps,axis=0)[::-1],axis=0)
    radius=1+int(np.flatnonzero(np.any(drop>=margin,axis=1))[0])
    site=int(np.all(groups@gaps<margin))
    return w,int(radius>1),site,radius

def aware(target,ref,q):
    # Omit observed transition j-1 across missing index j.
    d=sign(target)
    r=windows(ref.sum(axis=0),30)[1:30]
    left=r[:,:-1]*d
    right=r[:,1:]*d
    table=(np.cumsum(left,axis=1)-left)+(np.cumsum(right[:,::-1],axis=1)[:,::-1]-right)
    winners=table.max(axis=1)
    w=winner(winners)
    pos=int(q>0 and w==0 and table[14,q-1]==winners[14])
    return w,pos

def panel(p):
    with open(f'widths{p}.csv') as f:raw=list(csv.reader(f))[1:]
    outcomes=[]
    controls=[]
    for t in sorted(set(r[0] for r in raw)):
        frame=[r for r in raw if r[0]==t]
        for _,site,k,*x in frame:
            refs=[r for r in frame if r[1]!=site]
            ref=sign(np.array([r[3:] for r in refs],dtype=np.int64))
            groups=np.array([[int(r[1]==s) for r in refs] for s in sorted(set(r[1] for r in refs))])
            clean=np.array(x,dtype=np.int64)[15:46]
            full=assess(clean,ref,groups)
            short=assess(clean[:30],ref,groups)
            eligible=int(all(y[:3]==(0,1,1) for y in (full,short)))
            controls.append([t,site,k,*full,*short,eligible,aware(clean[:30],ref,0)[0]])
            if eligible:
                for q in range(1,30):
                    cut=np.delete(clean,q)
                    outcomes.append([t,site,k,q,*assess(cut,ref,groups),*aware(cut,ref,q)])
    for fname,cols,rows in [('controls','full ft fs fr short st ss sr eligible gap',controls),
                            ('cases','q ungapped tree_stable site_stable radius gap position',outcomes)]:
        with open(f'{fname}{p}.csv','w') as f:
            csv.writer(f,lineterminator='\n').writerows([['frame','site','tree']+cols.split()]+rows)
if __name__=='__main__':panel(int(sys.argv[1]))
