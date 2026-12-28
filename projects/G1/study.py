"""Exact enumeration of labeled-species schedules. Python 3.11+, stdlib."""
import csv
import gzip
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import comb, factorial, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def graphs(n):
    yield 'path', [(i, i + 1) for i in range(n-1)]
    if n == 3:
        yield 'triangle', [(0, 1), (1, 2), (2, 0)]
    if n >= 4:
        yield 'star', [(0, i) for i in range(1, n)]
        yield 'pair', [(0, 1), (2, 3)]
    if n == 5:
        yield 'branch', [(0, 1), (0, 2), (0, 3), (3, 4)]


def enumerate_profiles(n, g, edges):
    """Each nonempty binary vector is the history of one species."""
    records = defaultdict(Counter)
    history = list(product((0, 1), repeat=n))[1:]
    increments = [row + tuple(row[u]*row[v] for u, v in edges) for row in history]
    for h in combinations_with_replacement(increments, g):
        sums = tuple(map(sum, zip(*h))) if h else (0,)*(n + len(edges))
        weight = factorial(g) // prod(factorial(v) for v in Counter(h).values())
        records[sums[:n]][sums[n:]] += weight
    assert sum(sum(d.values()) for d in records.values()) == (2**n-1)**g
    return records


def bounds(g, r, edges):
    return (tuple(max(0, r[u]+r[v]-g) for u, v in edges),
            tuple(min(r[u], r[v]) for u, v in edges))


def witness(g, r, edges, c):
    # The tested forests are oriented in parent-before-child order.
    parents = {v: (u, k) for (u, v), k in zip(edges, c)}
    pool = set(range(g))
    seen, surveys = set(), []
    for i, size in enumerate(r):
        u, k = parents.get(i, (None, 0))
        parent = set() if u is None else surveys[u]
        available = sorted(pool - seen) + sorted(seen - parent)
        survey = set(sorted(parent)[:k] + available[:size-k])
        surveys.append(survey)
        seen.update(survey)
    assert seen == pool and tuple(map(len, surveys)) == r
    assert tuple(len(surveys[u] & surveys[v]) for u, v in edges) == c


def choose(a, b):
    return comb(a, b) if 0 <= b <= a else 0


def count(g, r, edges, c):
    roots = set(range(len(r))) - {v for _, v in edges}
    result = 0
    for x in range(g+1):
        ways = prod(choose(x, r[i]) for i in roots)
        for (u, v), k in zip(edges, c):
            ways *= choose(r[u], k) * choose(x-r[u], r[v]-k)
        result += (-1)**(g-x) * comb(g, x) * ways
    return result


def objectives(r, edges, d, low, high, budget, weights):
    den = [r[u]+r[v] for u, v in edges]
    benefit = [Q(2*w, z) if z else Q() for z, w in zip(den, weights)]
    base = sum(w for z, w in zip(den, weights) if z)

    def cost(c):
        return base - sum(b*k for b, k in zip(benefit, c))

    greedy = list(low)
    spare = budget - sum(low)
    for j in sorted(range(len(edges)), key=benefit.__getitem__, reverse=True):
        take = min(spare, high[j]-low[j])
        greedy[j] += take
        spare -= take
    actual = list(map(cost, d))
    assert cost(greedy) == min(actual) and cost(low) == max(actual)
    return min(actual) - cost(high)


def covariances(r, edges, d):
    total = sum(d.values())
    scale = [r[u]*r[v] for u, v in edges]
    sums = [sum(c[i]*w for c, w in d.items()) for i in range(len(edges))]
    normalized = set()
    for i, j in combinations(range(len(edges)), 2):
        cross = sum(c[i]*c[j]*w for c, w in d.items())
        normalized.add(Q(total*cross - sums[i]*sums[j], total**2*scale[i]*scale[j]))
    assert len(normalized) == 1 and max(normalized) <= 0
    return normalized.pop()


def string(v):
    return ' '.join(map(str, v))


def check(name, n, g, edges, raw):
    records = enumerate_profiles(n, g, edges)
    assert set(records) == {r for r in product(range(g+1), repeat=n) if sum(r) >= g}
    supported = tested = strict = zero = 0
    gaps = [Q(), Q()]
    triangle_failure = None
    for r, d in sorted(records.items()):
        for c, multiplicity in sorted(d.items()):
            raw.write(f'{name},{n},{g},{string(r)},{string(c)},{multiplicity}\n'.encode())
        supported += len(d)
        low, high = bounds(g, r, edges)
        budget = sum(r)-g
        feasible = set()
        for c in product(*(range(a, b+1) for a, b in zip(low, high))):
            tested += 1
            if sum(c) <= budget:
                feasible.add(c)
            if name != 'triangle':
                assert count(g, r, edges, c) == d[c]
                if c in feasible:
                    witness(g, r, edges, c)
        if name == 'triangle':
            if feasible != set(d) and triangle_failure is None:
                triangle_failure = (g, r, sorted(feasible), sorted(d))
            continue
        assert feasible == set(d)
        for index, weights in enumerate(([1]*len(edges), range(1, len(edges)+1))):
            gaps[index] = max(gaps[index], objectives(r, edges, d, low, high, budget, weights))
        if len(edges) >= 2 and min(r) > 0:
            value = covariances(r, edges, d)
            strict += value < 0
            zero += value == 0
    return [name,n,g,len(records),supported,tested,*gaps,strict,zero], triangle_failure


def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    failures = []
    with gzip.GzipFile(HERE/'raw.csv.gz', 'wb', mtime=0) as raw, (HERE/'summary.csv').open('w') as f:
        raw.write(b'graph,n,G,r,c,count\n')
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['graph','n','G','margins','observed','box','unit_gap','ordered_gap','negative','zero'])
        rows = []
        for n in range(2, 6):
            for name, edges in graphs(n):
                for g in range(5):
                    row, failure = check(name, n, g, edges, raw)
                    rows.append(row)
                    out.writerow(row)
                    if failure:
                        failures.append(failure)
    trees = [r for r in rows if r[0] != 'triangle']
    assert failures and all(max(r[i] for r in trees) > 0 for i in (6, 7))
    print('Triangle failure (G, sizes, predicted, observed)', failures[0])
    print('Forest totals (margins, observed, box, negative, zero)',
          [sum(r[i] for r in trees) for i in (3, 4, 5, 8, 9)])
    print('Largest baseline gaps', *(max(r[i] for r in trees) for i in (6, 7)))
    print('All forest tests passed. Maximum absolute error 0.')


if __name__ == '__main__':
    main()
