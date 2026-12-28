"""Exact impulse experiment."""
import csv
from functools import cache


def energy(n, m, mask, a2, wrap):
    gaps = [i for i in range(n) if mask >> i & 1]
    total = 0
    for i in range(n):
        x = [0]*n
        x[i] = 4
        x[(i+1) % n] = 2*a2
        for j in gaps:
            x[j] = (x[j-1]+x[(j+1) % n])//2
        if wrap:
            x += x[:2*m-1]
        s = [0]
        for v in x:
            s.append(s[-1]+v)
        total += sum((s[k+2*m]-2*s[k+m]+s[k])**2
                     for k in range(len(s)-2*m))
    return total


def cases():
    for n in range(9, 18):
        for m in range(2, (n-1)//4+1):
            for mask in range(1 << n):
                if mask & (mask << 1 | mask >> (n-1)):
                    continue
                yield n, m, mask, 0, 1
    for m in range(2, 6):
        for i, j in [(4, 6), (4, 10), (0, 2), (0, 8)]:
            for a2, wrap in [(0, 0), (1, 1), (-1, 1)]:
                yield 24, m, (1 << i)+(1 << j), a2, wrap


if __name__ == '__main__':
    baseline = cache(energy)
    with open('raw.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow('n m mask a2 wrap filled complete'.split())
        for n, m, mask, a2, wrap in cases():
            w.writerow([n, m, mask, a2, wrap, energy(n, m, mask, a2, wrap),
                        baseline(n, m, 0, a2, wrap)])
