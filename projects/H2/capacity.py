"""Evaluate sharp cyclic capacity in external and internal energy units.

For exact continuous operation use integers or fractions.Fraction for every
input. No thickness bound on within-bin subintervals. At most one sign active.
"""
from fractions import Fraction
from itertools import accumulate


def worst(A, lower, upper, a, b, integral=False):
    """Return None when no cyclic trace is feasible under these box bounds."""
    n = len(A)
    if n == 0 or len(lower) != n or len(upper) != n or not (0 < a <= b):
        raise ValueError('shape or conversion coefficients')
    if any(not (max(0,x) <= l <= h) for x,l,h in zip(A,lower,upper)):
        return None
    loss = b-a
    if loss:
        K = Fraction(b*sum(A),loss)
        if integral and K.denominator != 1:
            return None
    else:
        if sum(A):
            return None
        K = sum(upper)
    spare = K-sum(lower)
    room = [h-l for h,l in zip(upper,lower)]
    free = sum(upper)-K
    if min(spare,free) < 0:
        return None
    energy = [b*x-loss*l for x,l in zip(A,lower)]
    partial = list(accumulate(energy*2,initial=0))
    extra = list(accumulate(room*2,initial=0))
    best = 0
    for i in range(n):
        for width in range(n+1):
            j = (i+width)%n
            charge = lower[i] + (lower[j] if j != i else 0)
            boundary = room[i] + (room[j] if j != i else 0)
            stop = i+max(width,1)
            inside = partial[stop]-partial[i+1]
            inside_room = extra[stop]-extra[i+1]
            score = a*(charge+min(spare,boundary)) + inside - loss*max(0,inside_room-free)
            best = max(best,score)
    return best


def ticks(ns, A, a, b):
    return worst(A,[max(0,x) for x in A],[(n+x)//2 for n,x in zip(ns,A)],a,b,True)


def continuous(durations, A, C, D, a, b):
    """Per-bin durations, net injections, positive charge/discharge rate caps."""
    if not len(durations) == len(A) == len(C) == len(D):
        raise ValueError('length mismatch')
    if min(*durations,*C,*D) <= 0:
        raise ValueError('durations and power caps must be positive')
    bounds = [Fraction(c*(d*t+x),c+d) for t,x,c,d in zip(durations,A,C,D)]
    return worst(A,[max(0,x) for x in A],bounds,a,b)
