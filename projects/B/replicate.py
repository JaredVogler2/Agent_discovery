"""Verify CSV energies by direct covariance propagation. Python 3.9+, stdlib."""
import csv
from functools import lru_cache
from pathlib import Path


@lru_cache(None)
def kernel(n, m, wrap):
    """Collect the lag products of every allowed contrast as unordered pairs."""
    terms = {}
    for start in range(n if wrap else n - 2*m + 1):
        for j in range(2*m):
            for k in range(j, 2*m):
                pair = tuple(sorted(((start+j) % n, (start+k) % n)))
                product = -1 if j < m <= k else 1
                terms[pair] = terms.get(pair, 0) + product * (1 if j == k else 2)
    return [(i, j, c) for (i, j), c in terms.items() if c]


@lru_cache(None)
def covariance(n, a2):
    # Covariance of twice the input process. Cyclic MA(1) has only three lags.
    return [[4 + a2*a2 if i == j else 2*a2 if (i-j) % n in (1, n-1) else 0
             for j in range(n)] for i in range(n)]


def energy(n, m, mask, a2, wrap):
    cov = covariance(n, a2)
    # Summing two copies of the twice-scaled inputs gives fourfold scaling.
    indices = [((i-1) % n, (i+1) % n) if mask >> i & 1 else (i, i)
               for i in range(n)]
    total = 0
    for i, j, coefficient in kernel(n, m, wrap):
        a, b = indices[i]
        c, d = indices[j]
        total += coefficient * (cov[a][c] + cov[a][d] + cov[b][c] + cov[b][d])
    return total


def verify():
    expected = {(n, m, mask, 0, 1)
                for n in range(9, 18) for m in range(2, (n-1)//4 + 1)
                for mask in range(1 << n)
                if not mask & ((mask >> 1) | ((mask & 1) << (n-1)))}
    sensitivity = {(24, m, (1 << i) + (1 << j), a2, wrap)
                   for m in range(2, 6) for i, j in [(4, 6), (4, 10), (0, 2), (0, 8)]
                   for wrap, a2 in [(0, 0), (1, 1), (1, -1)]}
    seen = set()
    with Path(__file__).with_name('raw.csv').open(newline='') as f:
        for row in csv.DictReader(f):
            n, m, mask, a2, wrap, filled, complete = (
                int(row[k]) for k in 'n m mask a2 wrap filled complete'.split())
            key = n, m, mask, a2, wrap
            if key in seen:
                raise ValueError(('duplicate', key))
            seen.add(key)
            pair = energy(*key), energy(n, m, 0, a2, wrap)
            if pair != (filled, complete):
                raise ValueError((key, pair, filled, complete))
    if expected | sensitivity != seen:
        raise ValueError(('coverage mismatch', len((expected | sensitivity) ^ seen)))
    print(f'Covariance check passed for both energies in {len(expected)} primary '
          f'and {len(seen - expected)} additional rows.')


if __name__ == '__main__':
    verify()
