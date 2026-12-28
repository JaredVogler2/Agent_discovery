"""Quotient the incidence matrices by permutations of species."""
import csv
from itertools import combinations_with_replacement, product


def enumerate_histories(n, g):
    histories = list(product((0, 1), repeat=n))[1:]
    costs = {}
    for h in histories:
        path = sum(x < y for x, y in zip(h, h[1:]))
        costs[h] = path + (h[-1] < h[0]), path
    best = {}
    for rows in combinations_with_replacement(histories, g):
        r = tuple(map(sum, zip(*rows))) if g else (0,)*n
        cycle = sum(costs[h][0] for h in rows)
        path = sum(costs[h][1] for h in rows)
        a, b = best.get(r, (n*g, n*g))
        best[r] = min(a, cycle), min(b, path)
    return best


if __name__ == '__main__':
    with open('raw.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['n','G','r','cycle','path'])
        for n in range(3, 7):
            for g in range(5):
                for r, pair in sorted(enumerate_histories(n,g).items()):
                    w.writerow([n,g,' '.join(map(str,r)),*pair])

