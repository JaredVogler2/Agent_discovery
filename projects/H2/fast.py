"""O(n log n) exact scan. Gross bounds and conversion parameters as in capacity.py."""
from bisect import bisect_left
from fractions import Fraction
from itertools import accumulate


class MaxTree:
    """Store componentwise maxima, using None for an empty interval."""
    def __init__(self,n):
        self.size = 1 << (n-1).bit_length()
        self.data = [None]*(2*self.size)

    def set(self,i,value):
        i += self.size
        self.data[i] = value
        while i>1:
            i //= 2
            x,y = self.data[2*i],self.data[2*i+1]
            if x is None or y is None:
                self.data[i] = x if y is None else y
            else:
                self.data[i] = max(x[0],y[0]), max(x[1],y[1])

    def query(self,left,right,component):
        l,r = left+self.size,right+self.size
        best = None
        while l<r:
            if l%2:
                value = self.data[l]
                if value is not None and (best is None or value[component]>best):
                    best=value[component]
                l+=1
            if r%2:
                r-=1
                value = self.data[r]
                if value is not None and (best is None or value[component]>best):
                    best=value[component]
            l//=2
            r//=2
        return best


def fast(A,lower,upper,a,b,integral=False):
    n=len(A)
    if n==0 or n!=len(lower) or n!=len(upper) or not (0<a<=b):
        raise ValueError('shape or conversion coefficients')
    if any(not (max(0,x)<=l<=u) for x,l,u in zip(A,lower,upper)):
        return None
    loss=b-a
    if loss:
        K=Fraction(b*sum(A),loss)
        if integral and K.denominator!=1:
            return None
    else:
        if sum(A):
            return None
        K=sum(upper)
    S,F=K-sum(lower),sum(upper)-K
    if min(S,F)<0:
        return None
    low=list(lower)*2
    room=[u-l for u,l in zip(upper,lower)]*2
    E=list(accumulate([b*x-loss*l for x,l in zip(A,lower)]*2,initial=0))
    R=list(accumulate(room,initial=0))
    # Both same-bin extrema are increasing in that bin's gross charge.
    best=0
    for i,x in enumerate(A):
        u=low[i]+min(S,room[i])
        best=max(best,a*u,b*(u-x))
    if n==1:
        return best

    indices=sorted(range(2*n),key=lambda i:(room[i],i))
    rank={i:k for k,i in enumerate(indices)}
    sorted_room=[room[i] for i in indices]
    trees=MaxTree(2*n),MaxTree(2*n)

    def insert(i,h):
        X=a*low[i]-E[i+1]+h*loss*R[i+1]
        trees[h].set(rank[i],(X,X+a*room[i]))

    first_unpenalized=1
    for i in range(1,n):
        insert(i,0)
    for j in range(n,2*n):
        if j>n:
            old=j-n
            trees[int(old<first_unpenalized)].set(rank[old],None)
            first_unpenalized=max(first_unpenalized,old+1)
            insert(j-1,0)
        while first_unpenalized<j and R[first_unpenalized+1]<R[j]-F:
            i=first_unpenalized
            trees[0].set(rank[i],None)
            insert(i,1)
            first_unpenalized+=1
        cut=bisect_left(sorted_room,S-room[j])
        for h,tree in enumerate(trees):
            offset=a*low[j]+E[j]-h*loss*(R[j]-F)
            left=tree.query(0,cut,1)
            right=tree.query(cut,2*n,0)
            if left is not None:
                best=max(best,offset+left+a*room[j])
            if right is not None:
                best=max(best,offset+right+a*S)
    return best


def continuous_fast(T,A,C,D,a,b):
    if not len(T)==len(A)==len(C)==len(D) or min(*T,*C,*D)<=0:
        raise ValueError('invalid durations or caps')
    return fast(A,[max(0,x) for x in A],
                [Fraction(c*(d*t+x),c+d) for t,x,c,d in zip(T,A,C,D)],a,b)
