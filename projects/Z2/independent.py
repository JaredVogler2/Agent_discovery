"""Exact squared maximum gap for the registered tangent family."""
from fractions import Fraction as F
from math import sqrt
a=F(4,5)
rho=F(1,2)
last=None
for n in range(5,19):
    t=F(1,2**n)
    br=-rho+4*t*t
    cr=-rho-4*t*t
    b2=br*br+t*t
    d2=((cr+a)**2+t*t)/((1+a*cr)**2+(a*t)**2)
    assert b2<=rho**2 and d2<=rho**2
    denom=[((1+cr)**2+t*t)**2,
           ((1+t)**2+cr**2)*((1-t)**2+cr**2),
           ((1-cr)**2+t*t)**2]
    assert min(denom)==denom[0]
    gap2=256*t**6/denom[0]
    if last is not None: ratio=last/gap2
    last=gap2
assert F(792,100)**2<ratio<F(808,100)**2
print('last gap ratio %.10f, cubic coefficient %.10f'%(sqrt(ratio),sqrt(gap2/t**6)))
