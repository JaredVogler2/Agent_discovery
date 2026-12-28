"""Enumerate directed path cones, compare their minimax fits with run counts."""
import csv,itertools
import numpy as np
from order import known


def guaranteed(word,r):
    for a in [0,2]:
        runs=itertools.groupby(x for x in word if x in (1,a))
        if sum(1 for _ in runs)<r+3:
            return False
    return True


def main():
    words=sorted(set(itertools.permutations([0,1,2]*3)))
    E=np.array(words)
    y=np.logaddexp(-2*E,-1-E)
    base=known(E[0],y[0])
    best=np.full(len(E),np.inf)
    with open('turns.csv','w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(['r','word','protect','distance'])
        for r in range(4):
            for signs in itertools.product((-1,1),repeat=8):
                if np.count_nonzero(np.diff(signs))!=r:
                    continue
                a,b=zip(*[(i,j) if signs[i]>0 else (j,i)
                          for i,j in itertools.combinations(range(9),2)
                          if len(set(signs[i:j]))==1])
                s,h=E[:,a]-E[:,b],y[:,a]-y[:,b]
                # Group all constraints with identical slope before solving dual.
                g={k:np.where(s==k,h,-np.inf).max(axis=1) for k in range(-2,3)}
                val=np.maximum.reduce([g[0],g[1],g[2],np.zeros(len(E))])
                for i,j in itertools.product((1,2),repeat=2):
                    val=np.maximum(val,(j*g[-i]+i*g[j])/(i+j))
                best=np.minimum(best,val/2)
            flags=np.array([guaranteed(w,r) for w in words])
            err=flags!=(abs(best-base)<1e-8)
            print(r,len(words),sum(flags),sum(err))
            assert not err.any()
            for w,flag,d in zip(words,flags,best):
                writer.writerow([r,''.join(map(str,w)),int(flag),d])


if __name__=='__main__':
    main()
