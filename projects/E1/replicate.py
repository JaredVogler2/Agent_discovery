"""Independent exact projection check for E1 raw.csv, Python 3.9+."""
import csv
from fractions import Fraction
from math import lcm
from pathlib import Path


def required():
    # Choose all subsets of the n-1 potential cut positions.
    for n in range(6, 14):
        for mask in range(1 << (n - 1)):
            cuts = [0] + [i for i in range(1, n) if mask & (1 << (i-1))] + [n]
            sizes = tuple(b-a for a, b in zip(cuts, cuts[1:]))
            if max(sizes) <= n // 3:
                for m in range(1, n // 3 + 1):
                    yield sizes, 'white', m

    def partitions(n, largest):
        if largest == 1:
            yield (1,) * n
            return
        for count in range(n // largest + 1):
            for small in partitions(n - count * largest, largest - 1):
                yield small + (largest,) * count

    for m in range(1, 9):
        for sizes in partitions(24, 8):
            yield sizes, 'white', m
        for mode in ('ordinary', 'ma'):
            yield (4, 2) + (1,) * 18, mode, m
            yield (4,) + (1,) * 6 + (2,) + (1,) * 12, mode, m


def loss(sizes, mode, m):
    # Linear interpolation of phase replaces increments by their block mean.
    # This projection is symmetric, so apply it to the filter, not the data.
    n = sum(sizes)
    scale = lcm(*sizes)
    h = [-scale] * m + [scale] * m + [0] * (n - 2*m)

    def energy(v):
        if mode == 'ma':
            # 4 * covariance has diagonal 5, nearest-neighbor entries 2.
            return sum(x * (5*x + 4*v[i-1]) for i, x in enumerate(v))
        return sum(x*x for x in v)

    baseline = energy(h)
    difference = 0
    for _ in range(n - 2*m + 1 if mode == 'ordinary' else n):
        projected = []
        for b in sizes:
            offset = len(projected)
            projected.extend([sum(h[offset:offset+b]) // b] * b)
        difference += baseline - energy(projected)
        h = h[-1:] + h[:-1]
    return Fraction(difference, scale**2 * (4 if mode == 'ma' else 1))


def main():
    pending = set(required())
    count = len(pending)
    with Path(__file__).with_name('raw.csv').open(newline='') as handle:
        for row in csv.DictReader(handle):
            key = tuple(map(int, row['blocks'].split())), row['mode'], int(row['m'])
            if key not in pending:
                raise ValueError('Unexpected or duplicate key', key)
            pending.remove(key)
            checked = loss(*key)
            if checked != Fraction(row['loss']):
                raise ValueError('Loss mismatch', key, checked, row['loss'])
    if pending:
        raise ValueError('Missing rows', len(pending), next(iter(pending)))
    print(f'Projection check passed for all {count} rows. Maximum absolute error 0.')


if __name__ == '__main__':
    main()
