"""Exact director signatures for the fixed six-row comparison."""
import csv
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import lcm
import numpy as np
from cycles import families,cycle,signature,broad
from directors import solve
from contact import widths

@lru_cache(None)
def kernel(m,k):
    eye=np.eye(m,dtype=np.int64)
    shift=np.roll(eye,1,axis=0)
    A=2*eye+k*(2*eye-shift-shift.T)
    aug=[[F(int(t)) for t in row] for row in np.hstack([A,eye])]
    for i in range(m):
        aug[i]=[u/aug[i][i] for u in aug[i]]
        for j in range(m):
            if j!=i:
                aug[j]=[x-aug[j][i]*y for x,y in zip(aug[j],aug[i])]
    inv=[row[m:] for row in aug]
    denom=lcm(*(x.denominator for row in inv for x in row))
    G=np.array([[int(denom*u) for u in row] for row in inv],dtype=np.int64)
    assert (A@G==denom*eye).all()
    B=eye+shift
    M=2*denom*eye-B.T@G@B
    assert abs(M).max()<10000
    return M,2*denom

@lru_cache(None)
def term(word,marks):
    u=np.array(list(map(int,word)))
    b=np.array(list(map(int,marks)))
    d=np.roll(u,-1)-u
    gap=b+np.roll(b,-1)
    Z=d[:,None]*np.eye(3,dtype=np.int64)[gap]
    result=[abs(Z).sum(axis=0)]
    for k in range(3):
        M,_=kernel(len(word),k)
        result.append((Z.T@M@Z)[np.triu_indices(3)])
    both=''.join(str(1-int(bit)) for bit in word)
    relaxed=min(cycle(w,v) for a in [word,both] for w,v in [(a,marks),(a[::-1],marks[::-1])])
    return np.concatenate(result),relaxed

def reduced(r,rows):
    sums=[]; hist=defaultdict(int)
    for direction,own,cross,words in families(r,'1100',rows):
        total=np.zeros(21,dtype=np.int64)
        for w,bit in zip(words,own):
            v,key=term(w,cross)
            total+=(1+int(bit))*v
            hist[direction,key]+=1+int(bit)
        sums.append(total)
    M=np.array(sums)
    return (M[:,:3].tobytes(),M[:,:9].tobytes(),M[:,[0,1,2,*range(9,15)]].tobytes(),
            M.tobytes(),tuple(sorted(hist.items())),signature(2,1,r,'1100',rows))

def sample_forces(r,rows):
    for _,own,cross,words in families(r,'1100',rows):
        for e in [0,.01,.05,.1]:
            val,_,_=solve(cross,words,2,e,1)
            yield widths(own,2)@val[:,-1]

if __name__=='__main__':
    labels=['T','k0','k1','all','relaxed','signed']
    words=[''.join(x) for x in product('01',repeat=4) if x.count('1')==2]
    cells=[u for u in product(words,repeat=6) if all(col.count('1')==3 for col in zip(*u))]
    assert len(cells)==1860
    counts=np.zeros((6,2),int)
    miss=None
    extra=None
    with open('partitions.csv','w') as f:
        wr=csv.writer(f,lineterminator='\n')
        wr.writerow(['layout','method','groups','mixed'])
        for mask in product('01',repeat=6):
            r=''.join(mask)
            keys=[reduced(r,u) for u in cells]
            flags=[broad(r,u) for u in cells]
            for j,label in enumerate(labels):
                groups=defaultdict(list)
                for i,key in enumerate(keys):
                    groups[key[j]].append(i)
                mixed=0
                for group in groups.values():
                    mixed+=int(len({flags[i] for i in group})>1)
                    for k in {1:[0],2:[0],3:[0,1,2],4:[3],5:[4]}.get(j,[]):
                        assert len({keys[i][k] for i in group})==1
                    if j==0 and (miss is None or miss[0]==r):
                        u=group[0]
                        for v in group[1:]:
                            if keys[u][2]!=keys[v][2]:
                                miss=min(miss or (r,u,v),(r,u,v))
                                break
                    if j==3 and (extra is None or extra[0]==r):
                        for u in group:
                            if extra and extra[1]<u:break
                            for v in group:
                                if u<v and flags[u]!=flags[v] and keys[u][4]!=keys[v][4]:
                                    extra=min(extra or (r,u,v),(r,u,v))
                                    break
                wr.writerow([r,label,len(groups),mixed])
                counts[j]+=[len(groups),mixed]
    for label,n in zip(labels,counts):
        print(label,*n)
    for label,case in [('T_only',miss),('extra',extra)]:
        if case is None:
            print(label,'none')
            continue
        r,u,v=case
        print(label,r,''.join(cells[u]),''.join(cells[v]))
        for j in [u,v]:
            print('forces',' '.join(format(x,'.10g') for x in sample_forces(r,cells[j])))
    assert miss is not None and counts[2,1]>0
