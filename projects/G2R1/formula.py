"""Exact information per squared contrast in units of inverse visit variance."""
from fractions import Fraction as F


def fixed(Y,k,u,h):
    v=2*Y-k-u
    if min(u,v)==0:
        return F(0)
    H=F(u**3-u+v**3-v,12)
    if H==0:
        return F(0)
    return 1/(F(1,u)+F(1,v)+(h+F(k,2))**2/H)


def robust(Y,k,h):
    if Y<2 or not 0<h<1 or not 0<=k<=Y:
        raise ValueError('outside modeled family')
    return min(fixed(Y,k,Y,h),fixed(Y,k,Y-k//2,h))
