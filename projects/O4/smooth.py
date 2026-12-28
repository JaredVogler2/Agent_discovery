"""Compare nested cohorts with all-subset averaging at a fixed target depth."""
import csv
import itertools
import sys
import numpy as np
from analyze import B, events, measures, read


def smooth(k):
    return np.where(k == 9, .25, k > 9)


def verify():
    a = np.arange(12)[:, None]
    b = np.arange(5)
    x = (a+b)%12 < [8, 9, 9, 10, 12]
    y = (a*5+b)%12 < [9, 9, 10, 11, 9]
    actual = np.array([measures(np.array([x.sum(axis=0)-x[i]>=9,
                                          y.sum(axis=0)-y[j]>=9], dtype=float))[-1]
                       for i, j in itertools.product(range(12), repeat=2)])
    ref = measures(np.array([smooth(x.sum(axis=0)), smooth(y.sum(axis=0))]))[-1]
    np.testing.assert_allclose(actual.mean(), ref, atol=1e-12)


def test(state):
    verify()
    rng = np.random.default_rng({'co':4703, 'ut':4704}[state])
    data = read(state)
    n = len(data)
    total = np.zeros((B, 3, 50))
    individual = np.zeros((B, 3))
    for v in data.values():
        x = events(v)[0]
        draws = rng.permuted(np.tile(np.arange(len(x)), (B, 1)), axis=1)
        k = x[draws[:, :11]].sum(axis=1)
        h = k+x[draws[:, 11]]
        flags = np.stack([k>=9, h>=9, smooth(h)], axis=1)
        centered = flags-flags.mean(axis=2, keepdims=True)
        total += centered
        individual += (centered**2).mean(axis=2)
    cov = ((total**2).mean(axis=2)-individual)/(n*(n-1))
    a, b, s = cov.T
    change, residual = b-a, s-a
    p = np.mean(change**2)
    q = np.mean(residual**2)
    r = (q/p)**.5
    se = lambda v: v.std(ddof=1)/np.sqrt(B)
    print('RMS B-A S-A', p**.5, q**.5)
    print('ratio and paired MC SE', r, r/2*se(residual**2/q-change**2/p))
    for name, x in [('B-A', change), ('S-A', residual)]:
        print(name, 'mean, SE, quantiles, positive', x.mean(), se(x), np.quantile(x,[.025,.5,.975]), (x>0).mean())
    assert abs(residual.mean()) <= 5*se(residual)
    with open(state+'-summary.csv') as f:
        rows = list(csv.DictReader(f))
    full = float(next(t['centered'] for t in rows if t['test']=='full'))
    print('full covariance', full, 'RMS A B S', np.mean((cov-full)**2,axis=0)**.5)


if __name__ == '__main__':
    test(sys.argv[1])
