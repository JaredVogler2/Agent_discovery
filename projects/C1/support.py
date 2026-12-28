"""Integer Gini support under arbitrary intervals on sorted cumulative sums."""
from functools import lru_cache

def rounded(x,total,q):
    return (2*q*x+total)//(2*total)

def interval(z,total,q):
    """Integer x in [0,total] whose x/total is reported as z/q, half-up."""
    return max(0,((2*z-1)*total+2*q-1)//(2*q)),min(total,((2*z+1)*total-1)//(2*q))

def support(n,total,bounds):
    """Return a numerator bitset and a witness function. Ranks are 1-based."""
    if n<1 or total<1 or any(not 1<=i<=n for i in bounds):
        raise ValueError('invalid ranks, population size or total')

    def steps(k,prev,left):
        rank=n-k+1
        lo,hi=bounds.get(rank,(0,total))
        for d in range(left//k+1):
            v=prev+d
            rest=left-k*d
            prefix=total-rest-(k-1)*v
            if lo<=prefix<=hi:
                yield v,rest,k*(n-k)*d

    @lru_cache(None)
    def visit(k,prev,left):
        if k==0:
            return int(left==0)
        out=0
        for v,rest,inc in steps(k,prev,left):
            out |= visit(k-1,v,rest)<<inc
        return out

    def witness(h):
        if h<0 or not (visit(n,0,total)>>h)&1:
            return None
        x=[]
        prev,left=0,total
        for k in range(n,0,-1):
            for v,rest,inc in steps(k,prev,left):
                if h>=inc and (visit(k-1,v,rest)>>(h-inc))&1:
                    x.append(v)
                    prev,left,h=v,rest,h-inc
                    break
        return tuple(x)
    return visit(n,0,total),witness

def values(bits):
    while bits:
        b=bits&-bits
        yield b.bit_length()-1
        bits^=b
