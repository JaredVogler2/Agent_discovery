"""Exact G2 enumerator, Python standard library only."""
from functools import cache
from math import gcd, lcm
from itertools import product
from gzip import GzipFile

@cache
def direct_ticks(p, i, d, e):
    return tuple(sum((t + s - i) % p < d for s in range(e)) for t in range(p))


def direct(W, starts, p, q, i, j, d, e):
    # Fit y = a*x + b. A second distinct point fixes the only possible slope.
    x, y = direct_ticks(p, i, d, e), direct_ticks(q, j, d, e)
    x0, y0 = x[starts[0] % p], y[starts[0] % q]
    dx = dy = 0
    for w in starts:
        for t in range(w, lcm(p, q, W), W):
            u, v = x[t % p] - x0, y[t % q] - y0
            if dx:
                if u*dy != v*dx:
                    return 'D'
            elif u*v > 0:
                dx, dy = u, v
            elif u or v:
                return 'D'
    return 'A' if dx else 'F'


@cache
def grouping(W, w, p, i, d, e, c):
    # Sum lengths of intersections with transit in current and next cycle.
    vals = []
    for k in range(c):
        group = set()
        for n in range(k, p // gcd(W, p), c):
            u = (w + n*W - i) % p
            group.add(max(0, min(d, u+e)-u) + max(0, min(d, u+e-p)))
        if len(group) != 1:
            return None
        vals.append(group.pop())
    return vals


def compressed(W, starts, p, q, i, j, d, e):
    P, Q = p // gcd(W, p), q // gcd(W, q)
    c = gcd(P, Q)
    pairs = set()
    for w in starts:
        x = grouping(W, w, p, i, d, e, c)
        y = grouping(W, w, q, j, d, e, c)
        if x is None or y is None:
            return 'D', False
        pairs.update(zip(x, y))
    if len(pairs) == 1:
        return 'F', True
    lo, hi = min(pairs), max(pairs)
    if hi[0] == lo[0] or hi[1] <= lo[1]:
        return 'D', True
    for u, v in pairs:
        if (u-lo[0])*(hi[1]-lo[1]) != (v-lo[1])*(hi[0]-lo[0]):
            return 'D', True
    return 'A', True


def designs():
    for W in range(2, 7):
        for p in range(2, 9):
            for q in range(p+1, 10):
                for i, j, d in product(range(p), range(q), range(1, min(2, p-1)+1)):
                    for mask in range(1, 2**W):
                        starts = tuple(w for w in range(W) if mask >> w & 1)
                        for e in range(1, min(3, p)+1):
                            yield W, starts, p, q, i, j, d, e
    yield 7, (0, 3), 1009, 1013, 0, 0, 2, 3


if __name__ == '__main__':
    with GzipFile('evidence.csv.gz', 'wb', mtime=0) as f:
        f.write(b'W,mask,p,q,i,j,d,e,direct,compressed,constant_groups\n')
        for args in designs():
            W, starts, *rest = args
            mask = sum(1 << w for w in starts)
            result = direct(*args)
            pred, singleton = compressed(*args)
            row = W, mask, *rest, result, pred, int(singleton)
            f.write((','.join(map(str, row))+'\n').encode())
