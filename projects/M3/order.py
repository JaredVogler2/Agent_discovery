"""Solve the one-turn envelope LPs by eliminating offsets, then dual vertices."""
import csv
import itertools
import numpy as np


def alt(word,a,b):
    seq=[x for x in word if x in (a,b)]
    return sum(i!=j for i,j in zip(seq,seq[1:]))>=3


def protected(word):
    return all(alt(word,e,m) for e in (0,max(word)) for m in range(1,max(word)))


def known(E,y):
    x=(E-E.min())/np.ptp(E)
    return ((1-x)*y[E.argmin()]+x*y[E.argmax()]-y).max()/2


def one_turn(E,y):
    """Rows of E and y are ordered by wavelength. Return minimum sup error per row."""
    nr,n=E.shape
    best=np.full(nr,np.inf)
    for pivot in range(n):
        # z_i <= z_j within both arms moving towards the pivot (peak).
        a,b=zip(*[*itertools.combinations(range(pivot+1),2),
                  *itertools.combinations(range(n-1,pivot-1,-1),2)])
        for i,j in [(a,b),(b,a)]:
            s=E[:,i]-E[:,j]
            h=y[:,i]-y[:,j]
            # min t >= max(0, max_k h_k + beta s_k), beta>=0.
            # Dual extreme mixtures put all weight on a nonnegative slope
            # or mix two opposing slopes to give slope zero.
            value=np.maximum(0,np.where(s>=0,h,-np.inf).max(axis=1))
            for k in range(len(a)):
                neg=s[:,k:k+1]
                good=(neg<0)&(s>0)
                gap=(s*h[:,k:k+1]-neg*h)/np.where(good,s-neg,1.)
                value=np.maximum(value,np.where(good,gap,-np.inf).max(axis=1))
            best=np.minimum(best,value/2)
    return best


def main():
    with open('orders.csv','w',newline='') as dst:
        writer=csv.writer(dst)
        writer.writerow('word protect m known envelope'.split())
        for n in (3,4):
            words=sorted(set(itertools.permutations(list(range(n))*2)))
            E=np.array(words,dtype=float)
            flag=np.array([protected(w) for w in words])
            equal=np.ones(len(words),bool)
            for m in range(1,n-1):
                k=1 if n==3 else 3
                y=np.logaddexp(-(k+1)*E,-k*m-E)
                base=np.array([known(a,b) for a,b in zip(E,y)])
                test=one_turn(E,y)
                assert (test<=base+1e-8).all()
                equal &= abs(test-base)<=1e-8
                print(n,m,base.min(),base.max(),'equal',sum(abs(test-base)<=1e-8))
                for w,f,b,t in zip(words,flag,base,test):
                    writer.writerow([''.join(map(str,w)),int(f),m,b,t])
            print(n,'words',len(words),'protected',sum(flag),'errors',sum(flag!=equal))
            assert (flag==equal).all()


if __name__=='__main__':
    main()
