"""Three additional three-bit summaries for 2024 only."""
from math import floor,sqrt,degrees
from cmath import phase
from support import scores

def index(x):
    # x already transformed to [0,8].
    assert -1e-8<=x<=8+1e-8
    if abs(x-round(x))<1e-12:
        x=round(x)
    return min(7,max(0,floor(x)))

def extra(r,h,d):
    beta=degrees(phase(r))
    small=abs(h)<1e-8
    octant=0 if small else floor((degrees(phase(h))+22.5)/45)%8
    octant_bound=max(1e-8,d*max(scores(beta+t,8,True)[octant] for t in (-135,135)))
    i=index(4*(1+(h/r).real*abs(r)/d))
    lo=i/4-1
    hi=lo+.25
    best=min(hi,max(lo,-sqrt(.5)))
    axial_bound=d*(sqrt(max(0,1-best**2))-best)/sqrt(2)
    radius_bound=d*(index(8*abs(h)/d)+1)/8
    threshold=abs(r)/sqrt(2)
    return small,dict(octant=octant_bound-threshold,axial=axial_bound-threshold,
                     radius=radius_bound-threshold)
