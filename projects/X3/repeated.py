"""Enclose each sharp half-margin by integer bisection and outward square roots."""
from math import isqrt

scale=10**36

def propagate(k,r,upper):
    x=0
    for _ in range(k):
        # In x coordinates, rise by 2r at constant hold.
        y=x+2*r
        rad=y*y+4*r*scale
        z=isqrt(rad)
        x=z+int(upper and z*z<rad)
    return x

def decimal(z):
    return f'{z//scale}.{z%scale:036d}'[:22]

for k in (1,2,3,5,10,25,100,1000):
    lo,hi=0,scale//2
    while hi-lo>10**10:
        mid=(lo+hi)//2
        if propagate(k,mid,True)<scale:lo=mid
        elif propagate(k,mid,False)>scale:hi=mid
        else:raise ArithmeticError('increase precision')
    # Round bracket outward to 20 places and recheck.
    unit=10**16
    lo=lo//unit*unit
    hi=(hi+unit-1)//unit*unit
    assert 0<lo<hi<scale//2
    assert propagate(k,lo,True)<scale<propagate(k,hi,False)
    print(k,decimal(lo),decimal(hi),decimal(k*lo),decimal(k*hi))
