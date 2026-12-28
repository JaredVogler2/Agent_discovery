"""Finite mission check. All lengths and intensities are exact integers."""
from collections import Counter
from functools import cache
from itertools import product
from math import gcd,lcm
from study import direct, compressed


@cache
def response(W, w, p, i, d, e, h):
    lit = {(i+j)%p for j in range(d)}
    return tuple(sum((t+k)%p in lit for k in range(e))
                 for t in range(w, W*h, W))


def finite(args, h):
    W, starts, p, q, i, j, d, e = args
    pairs = set()
    for w in starts:
        pairs.update(zip(response(W,w,p,i,d,e,h),response(W,w,q,j,d,e,h)))
    if len(pairs)==1:
        return 'F'
    x,y = zip(*pairs)
    a,b = min(x),min(y)
    sx,sy = max(x)-a,max(y)-b
    if not sx or not sy:
        return 'D'
    return 'A' if all((u-a)*sy==(v-b)*sx for u,v in pairs) else 'D'


def main():
    counts=Counter()
    transitions=Counter()
    largest=0
    for p in range(10,61):
        a=1,(0,),p,p+1,p-1,p-1,1,1
        assert finite(a,2*p-1)=='A' and finite(a,2*p)=='D'
        assert direct(*a)==compressed(*a)[0]=='D'
    print('Sharp family passed for p=10..60')
    for W in range(2,6):
        for p in range(10,15):
            for q in range(p+1,17):
                P,Q=p//gcd(p,W),q//gcd(q,W)
                h=P+Q-gcd(P,Q)
                largest=max(largest,lcm(P,Q)-h)
                for mask in range(1,1<<W):
                    starts=tuple(w for w in range(W) if mask>>w&1)
                    for i,j,d,e in product(range(p),range(q),(1,2),(1,2)):
                        a=W,starts,p,q,i,j,d,e
                        result=finite(a,h)
                        assert result==direct(*a)==compressed(*a)[0],a
                        prev=finite(a,h-1)
                        counts[e]+=1
                        if result!=prev:
                            transitions[e,prev,result]+=1
                response.cache_clear()
    print('Classifications matched by exposure',sorted(counts.items()))
    print('Changes on final cycle',sorted(transitions.items()))
    print('Maximum cycles saved versus joint period',largest)


if __name__=='__main__':
    main()
