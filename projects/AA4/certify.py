"""Integer and rational certificate for the angle ordering used by rational.py."""
from fractions import Fraction as F
from itertools import combinations
from math import radians,sin
import csv
from contact import lock


def trellis(k,l,r,m):
    q=[F(1,4),(1+r)/8,r/4]
    yield q[2 if min(k,l)==1 else 1],F(0)
    for bit in range(6):
        if m>>bit&1:
            yield q[bit//2]*F(25,23),(r if bit%2 else 1)*F(25,92)


def bracket(k,l,r,m):
    gamma=lock(k,l,m,r=float(r))[0]
    center=F(sin(radians(gamma)))
    lo,hi=center-F(1,10**12),center+F(1,10**12)
    assert 0<lo<hi<1
    active=set()
    for a,b in trellis(k,l,r,m):
        assert 1-lo**2>(a+b*lo)**2
        if 1-hi**2<(a+b*hi)**2:
            active.add((a,b))
    assert len(active)==1
    return lo,hi,active.pop(),gamma


def main():
    count=0
    for row in csv.DictReader(open('rational.csv')):
        k,l,r=int(row['k']),int(row['l']),F(row['ratio'])
        # A mask contains at least one active switch in these balanced weaves.
        spans=[bracket(k,l,r,m) for m in range(1,64)]
        for (x,y,key,g),(u,v,key2,h) in combinations(spans,2):
            if key==key2:
                assert abs(g-h)<1e-9
            elif y<u:
                assert h-g>1e-9
            else:
                assert v<x and g-h>1e-9
        count+=1
    print(count,'layouts with ratio, 63 masks each, rational brackets confirm ordering')


if __name__=='__main__':
    main()
