"""Rational sign certificates on x=a+s*y, 0<=y<=1/4."""
from fractions import Fraction as F
from math import factorial,comb

def atan_bounds(q):
    partial=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(10))
    return partial,partial+F(1,21*q**21)

p,q=atan_bounds(5)
r,s=atan_bounds(239)
# Machin's identity
L,U=F(314159265,10**8),F(314159266,10**8)
assert L<16*p-4*s<16*q-4*r<U

def sign(m,side,alpha,beta):
    # alpha*A + beta*B for x=m/2+side*y, A,B as in draft.
    a=F(m,2)
    poly=[F(0)]*21
    poly[0]=alpha*(a-F(1,2))+beta*(a*a-F(3,8))
    poly[1]=side*(alpha+2*a*beta)
    poly[2]=F(beta)
    # Subtract cos and sin/pi times affine polynomials.
    for odd,(offset,slope) in enumerate([
        (alpha*(a-F(1,2))+beta*(a-F(3,8)),side*(alpha+beta)),
        (alpha*(2*a-2)+beta*(3*a-F(5,2)),side*(2*alpha+3*beta))]):
        for k in range(10):
            n=2*k+odd
            term=F((-1)**(m+k+1)*side**odd*2**n,factorial(n))
            for j,c in enumerate((offset,slope)):
                # k=9 is an absolute remainder bound from alternating tails.
                poly[n+j]+=min(term*c*L**(2*k),term*c*U**(2*k)) if k<9 else -abs(term*c)*U**(2*k)
    # Split if needed. Degree n Bernstein controls on [0,1/4].
    n=len(poly)-1
    controls=[sum(poly[k]*F(comb(j,k),comb(n,k)*4**k) for k in range(j+1)) for j in range(n+1)]
    zeros=1 if m==0 else (2 if m<3 else 0)
    assert controls[:zeros]==[0]*zeros
    assert min(controls[zeros:])>0,(m,side,alpha,beta,list(map(float,controls)))
    return float(min(controls[zeros:]))

if __name__=='__main__':
    print('anchor_twice direction B_min (2A-B)_min [strict controls only]')
    for m,side in [(0,1),(1,-1),(1,1),(2,-1),(2,1),(3,-1)]:
        print(m,side,sign(m,side,0,1),sign(m,side,2,-1))
