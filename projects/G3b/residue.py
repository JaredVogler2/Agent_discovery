"""Integer checks of necessary conditions. Run with assertions enabled."""
from math import isqrt

def ceilroot(k):
    return 1+isqrt(4*k-1)

def passes(k):
    c=ceilroot(k)
    r=c//2
    return 3*(r*(c-r)-k)<=r-1

qualified=nontrivial=0
for k in range(2,10001):
    c=ceilroot(k)
    # For r >= c the excess is nonpositive.
    slack=[3*(r*(c-r)-k)-(r-1) for r in range(1,c)]
    assert (max(slack)<=0)==passes(k)
    if passes(k):
        qualified+=1
        h=c
        L=h*(k+1-c)
        U=max(h*(k+1-r)-(h*k+r-1)//r for r in range(1,c))
        if U>L and isqrt(k)**2!=k:
            nontrivial+=1
for m in range(4,102):
    for k in (m*m-1,m*(m+1)-1):
        if k<=10000:
            assert passes(k)
assert nontrivial
print('qualifying k',qualified,'with U>L at h=c and nonsquare k',nontrivial)

strict=boundary=0
for h in range(1,17):
    for mask in range(1,1<<h):
        a=[i for i in range(h) if mask>>i&1]
        diam=max(min(abs(i-j),h-abs(i-j)) for i in a for j in a)
        cover=h-max(y-x for x,y in zip(a,a[1:]+[a[0]+h]))
        if 3*diam<h:
            assert cover==diam
            strict+=1
        if 3*diam==h and cover>diam:
            boundary+=1
assert boundary
print('strict subsets',strict,'boundary failures',boundary)

cases=steps=0
for h in range(1,13):
    for k in range(2,46):
        if not passes(k): continue
        c=ceilroot(k)
        L=h*(k+1-c)
        for r in range(1,k+1):
            top=h*(k+2-r)
            for e in range(top-2*h+1):
                # Smallest possible sum of the r long gaps in B.
                lower=h*(k+r)-min(e,(h-1)*(k-r))
                cap=top-e-L-1
                if r*cap<lower: continue
                cases+=1
                assert 3*e<h
                assert h*(k-r)+r*h*(c-r)<2*h*k
                for step in range(h,cap+1):
                    if step<2*h and step>h+e: continue
                    for diff in range(-e,e+1):
                        if (step-diff)%h: continue
                        steps+=1
                        assert 0<step-diff<=(h if step<2*h else h*(c-r))
assert cases and steps
print('candidate slack values',cases,'step checks',steps)
