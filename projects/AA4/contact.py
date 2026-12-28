from math import acos,atan2,hypot,degrees
import numpy as np


def widths(k,ratio=2):
    return np.array([ratio if i in (0,k) else 1 for i in range(6)])


def transitions(A):
    return np.abs(A-np.roll(A,-1,axis=-1))


def link_limit(q,w,t,s):
    # Solve (1-t/s)cos(gamma)-w sin(gamma)=q.
    b=1-t/s
    return degrees(acos(q/hypot(b,w))-atan2(w,b))


def lock(k,l,mask,a=.25,t=.04,s=.5,r=2):
    q=[a,a*(1+r)/2,a*r]
    candidates=[(degrees(acos(q[2 if min(k,l)==1 else 1])),'packing')]
    for j in range(6):
        if mask & 1<<j:
            w=a*(r if j%2 else 1)
            candidates.append((link_limit(q[j//2],w,t,s),f'q{j//2}w{j%2}'))
    return min(candidates)


def array(word):
    return np.array(list(word),dtype=int).reshape(6,6)
