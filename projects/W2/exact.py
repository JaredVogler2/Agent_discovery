"""Primal and dual certificates for a small finite family of box-support queries."""
import itertools
from collections import Counter
from sympy import Rational as R, sqrt, expand
from boxes import corners


def run(x,y,box):
    a,b,c,d,e,f=box
    result=corners(x,y,a,b,c,d,sqrt)
    if result:
        lo,hi=result
        def moment(measure,n):
            return expand(sum(p*z**n for z,p in measure)).simplify()
        L,H=moment(lo,3),moment(hi,3)
        assert L<=H
        if L<=f and H>=e:
            lam=(max(e,L)-L)/(H-L) if H>L else 0
            primal=[(z,expand((1-lam)*p)) for z,p in lo]+[(z,expand(lam*p)) for z,p in hi]
            assert all(x<=z<=y and p>=0 for z,p in primal)
            assert moment(primal,0)==1
            for i in (1,2,3):
                assert box[2*i-2]<=moment(primal,i)<=box[2*i-1]
            return 'measure'
    # Independent separating tests. Each polynomial is nonnegative over the entire support.
    def negative(*poly):
        return expand(sum(t*(hi if t>=0 else lo)
                          for t,lo,hi in zip(poly,(1,a,c,e),(1,b,d,f))))<0
    if negative(-x,1) or negative(y,-1):
        return 'first'
    if negative(x*x*-1,0,1) or negative(y*y,0,-1) or negative(a*a,-2*a,1) or negative(-x*y,x+y,-1):
        return 'second'
    if negative(-x**3,0,0,1) or negative(y**3,0,0,-1):
        return 'support cube'
    if negative(2*a**3,-3*a*a,0,1) or negative(c*sqrt(c),0,-3*sqrt(c),2):
        return 'lower tangent'
    if negative(-x*y*(x+y),x*x+x*y+y*y,0,-1) or negative(-x*x*y*y,0,x*x+x*y+y*y,-x-y):
        return 'upper chord'
    if b>x:
        r=(c-x*b)/(b-x)
        if negative(-x*r*r,r*r+2*x*r,-2*r-x,1):
            return 'lower cubic'
    if a<y:
        r=(y*a-d)/(y-a)
        if negative(y*r*r,-r*r-2*y*r,2*r+y,-1):
            return 'upper cubic'
    raise AssertionError((x,y,box))


if __name__=='__main__':
    counts=Counter()
    for x,y in itertools.combinations([R(i,4) for i in range(5)],2):
        for triple in itertools.product(range(8),repeat=3):
            counts[run(x,y,tuple(R(i+j,8) for i in triple for j in (0,1)))]+=1
    print(sum(counts.values()),dict(sorted(counts.items())))
