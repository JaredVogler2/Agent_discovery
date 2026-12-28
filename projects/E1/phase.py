"""Phase-domain energy by impulse enumeration."""
import csv
from fractions import Fraction as F
from math import lcm
from itertools import accumulate


def parts(n, cap, low=1, ordered=False):
    if n == 0:
        yield ()
    for i in range(low, min(n, cap)+1):
        for tail in parts(n-i, cap, low if ordered else i, ordered):
            yield (i,)+tail


def losses(blocks, mode, bound):
    n = sum(blocks)
    scale = 2*lcm(*blocks)
    total = [0]*bound
    for i in range(n):
        x = [0]*n
        x[i] = scale
        if mode == 'ma':
            x[(i+1) % n] = scale//2
        phase = list(accumulate(x, initial=0))
        filled = phase.copy()
        j = 0
        for b in blocks:
            for k in range(1, b):
                filled[j+k] = ((b-k)*phase[j]+k*phase[j+b])//b
            j += b
        for sign, p in [(1, phase), (-1, filled)]:
            if mode != 'ordinary':
                p.extend([v+p[n] for v in p[1:2*bound]])
            for m in range(1, bound+1):
                starts = n if mode != 'ordinary' else n-2*m+1
                total[m-1] += sign*sum((p[s+2*m]-2*p[s+m]+p[s])**2
                                       for s in range(starts))
    return [F(z, scale**2) for z in total]


def cases():
    for n in [*range(6, 14), 24]:
        for bs in parts(n, n//3, ordered=n != 24):
            yield bs, 'white'
    for bs in [(4, 2)+(1,)*18, (4,)+(1,)*6+(2,)+(1,)*12]:
        for mode in ('ordinary', 'ma'):
            yield bs, mode


if __name__ == '__main__':
    with open('raw.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['blocks', 'mode', 'm', 'loss'])
        for bs, mode in cases():
            for m, value in enumerate(losses(bs, mode, sum(bs)//3), 1):
                w.writerow([' '.join(map(str, bs)), mode, m, value])

