"""Third-moment range at a fixed support. Works with exact algebraic reals or floats."""
from math import sqrt


def corners(x,y,a,b,c,d,root=sqrt):
    l,u = max(a,x),min(b,y)
    if l > u:
        return None
    first,last = max(c,l*l),min(d,(x+y)*u-x*y)
    if first > last:
        return None
    left = min(u,root(first))
    right = max(l,(last+x*y)/(x+y)) if y else y

    def pair(anchor,m,v):
        if m == anchor or v == m*m:
            return [(m,1)]
        z = (v-anchor*m)/(m-anchor)
        p = (m-anchor)/(z-anchor)
        return [(z,p),(anchor,1-p)]

    return pair(x,left,first),pair(y,right,last)


def allowed(x,y,box,tol=0.):
    a,b,c,d,e,f = box
    result = corners(x,y,a-tol,b+tol,c-tol,d+tol)
    if not result:
        return False
    L,H = result
    return (sum(p*z**3 for z,p in L)<=f+tol and
            sum(p*z**3 for z,p in H)>=e-tol)
