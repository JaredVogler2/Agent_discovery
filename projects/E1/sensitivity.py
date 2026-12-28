"""Post hoc checks of the rounding radius and interior extension."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from inverse import kernel
from phase import losses
from replicate import loss


def rounded(y, n):
    y = list(y)
    c = Counter()
    for b in range(len(y), 2, -1):
        c[b] = round((y[-1]-y[b-3])*F(b, 8))
        for i in range(len(y)):
            y[i] -= c[b]*kernel(b, i+1)
    c[2] = round(y[-1]/3)
    c[1] = n-sum(k*v for k,v in c.items())
    return c


for bs in [(3,)+(6,)*5+(9,)*3, (4,)*3+(8,)*6]:
    curve = losses(bs, 'white', 12)
    padded = (1,)*23+bs+(1,)*23
    assert losses(padded, 'ordinary', 12) == curve
    assert all(v == loss(bs,'white',m) for m,v in enumerate(curve,1))
    for signs in product((-1,1),repeat=12):
        y = [v+s*F(16,100) for v,s in zip(curve,signs)]
        assert rounded(y,60) == Counter(bs)
    # Exploratory .33 radius failed. Retain it as a negative control.
    for radius in (F(33,100), F(17,100)):
        y = curve.copy()
        y[-1] += radius
        y[9] -= radius
        assert rounded(y,60)[12] == 1
    print(bs, 'projection and padding verified, 4096 corners passed at .16, false length 12 at .17')
