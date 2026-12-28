"""Finite cohort expectations and paired Monte Carlo for pointer years."""
from collections import defaultdict
import csv
from functools import lru_cache
from itertools import combinations
from math import comb, sqrt
from pathlib import Path
import sys
import numpy as np

DEPTH = [11, 12, 13]
B = 5000


def read(state, prefix=False):
    data = defaultdict(dict)
    with open(state+'-raw.csv') as f:
        reader = csv.reader(f)
        assert next(reader)[2:] == list(map(str, range(1896, 1950)))
        for code, series, *values in reader:
            data[code].setdefault(series[:-1] if prefix else series, list(map(int, values)))
    return {k: np.array(list(data[k].values())) for k in sorted(data) if len(data[k]) >= 13}


def events(x):
    prev = sum(x[:, j:j+50] for j in range(4))
    return 20*x[:, 4:] <= 3*prev, 4*x[:, 4:]/prev


@lru_cache(None)
def tail(n, k, m, q):
    return sum(comb(k, i)*comb(n-k, m-i) for i in range(q, m+1))/comb(n, m)


def check():
    for n in range(2, 10):
        for k in range(n+1):
            for m in range(1, n+1):
                for q in {(3*m+3)//4, 3*m//4+1}:
                    hit = [sum(i < k for i in subset) >= q for subset in combinations(range(n), m)]
                    assert sum(hit)/len(hit) == tail(n, k, m, q)


def joint(x):
    n = len(x)
    return ((x.sum(axis=0)**2 - (x*x).sum(axis=0))/(n*(n-1))).mean()


def measures(x):
    return [x.mean(), joint(x), joint(x-x.mean(axis=1, keepdims=True))]


def matrix(flags, m, strict=False):
    p = []
    for x in flags:
        count = len(x) if m is None else m
        q = 3*count//4+1 if strict else (3*count+3)//4
        p.append([tail(len(x), int(k), count, q) for k in x.sum(axis=0)])
    return np.array(p)


def diagnostic(out, name, data, depths=DEPTH, strict=False):
    if len(data) < 2:
        print(name, 'unavailable', len(data))
        return
    flags = [events(x)[0] for x in data.values()]
    probabilities = [matrix(flags, m, strict) for m in depths]
    if not strict:
        assert np.all(probabilities[1] >= probabilities[0])
        assert np.all(probabilities[1] >= probabilities[2])
    results = [measures(x) for x in probabilities]
    for m, stats in zip(depths, results):
        out.writerow([name, len(data), m, *stats])
    a, b, c = [x[-1] for x in results]
    print(name, len(data), a, b, c, 'L', 2*b/(a+c) if a+c else None)
    return np.array([a, b, c])


def simulate(flags, exact, seed):
    rng = np.random.default_rng(seed)
    # Aggregate binary values by year without storing the full simulation panel.
    years = np.zeros((B, 3, 50), dtype=np.int64)
    squares = np.zeros((B, 3), dtype=np.int64)
    for x in flags:
        draw = rng.permuted(np.tile(np.arange(len(x)), (B, 1)), axis=1)[:, :13]
        counts = x[draw[:, :11]].sum(axis=1)
        indicators = np.stack([counts >= 9, counts+x[draw[:, 11]] >= 9,
                               counts+x[draw[:, 11]]+x[draw[:, 12]] >= 10], axis=1)
        years += indicators
        squares += indicators.sum(axis=-1)**2
    n = len(flags)
    raw = (years*(years-1)).mean(axis=2)
    chance = (years.sum(axis=2)**2-squares)/2500
    cov = (raw-chance)/(n*(n-1))
    change = cov[:, 1]-(cov[:, 0]+cov[:, 2])/2
    error = cov.mean(axis=0)-exact
    se = cov.std(axis=0, ddof=1)/sqrt(B)
    print('simulation error', error, 'SE', se)
    print('difference intervals', np.quantile(change, [.025, .5, .975]), 'positive', (change>0).mean())
    assert np.all(abs(error) <= 5*se+1e-14)


def main(state):
    check()
    if state == 'nm':
        assert Path('az-summary.csv').is_file()
    data = read(state)
    assert len(data) >= 10
    flags = [events(x)[0] for x in data.values()]
    with open(state+'-summary.csv', 'w') as f:
        out = csv.writer(f)
        out.writerow('test collections m mean joint centered'.split())
        exact = diagnostic(out, 'primary', data)
        out.writerow(['full', len(data), 'all', *measures(matrix(flags, None))])
        for j, label in enumerate(['proportion', 'ratio']):
            x = np.array([events(v)[j].mean(axis=0) for v in data.values()])
            out.writerow([label, len(data), 'any', *measures(x)])
        diagnostic(out, 'strict', data, strict=True)
        diagnostic(out, 'prefix', read(state, True))
        diagnostic(out, 'deep', {k: x for k, x in data.items() if len(x) >= 17}, [15, 16, 17])
        for k in data:
            diagnostic(out, 'omit-'+k, {i: v for i, v in data.items() if i != k})
        for start in range(0, 50, 10):
            for m in DEPTH:
                x = np.delete(matrix(flags, m), np.s_[start:start+10], axis=1)
                out.writerow(['omit-'+str(1900+start), len(data), m, *measures(x)])
    simulate(flags, exact, {'az': 4701, 'nm': 4702, 'co': 4703, 'ut': 4704}[state])


if __name__ == '__main__':
    main(sys.argv[1])
