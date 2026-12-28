"""Exact synchronization diagnostic. Rows within strata are equally likely."""
import csv
from datetime import date
from itertools import permutations
import numpy as np
from analyze import panels, U

I, J = np.array(list(permutations(range(6), 2))).T


def moments(draws):
    n = draws[0].shape[1]
    total = np.zeros((n, n))
    common = independent = 0.
    for x in draws:
        assert np.allclose(x.mean(axis=0), 0.)
        cov = x.T@x/len(x)
        sq = x*x
        common += sq.sum(axis=1).var() + 4*np.sum(cov*total)
        independent += sq.var(axis=0).sum() + 4*np.dot(cov.diagonal(), total.diagonal())
        total += cov
    return np.array([np.trace(total), common, independent])


def check():
    draws = []
    for seed in [1, 2]:
        y = (np.arange(12).reshape(6, 2)**seed % 7)/5
        draws.append(y[I]-y[J])
    ss = (draws[0][:, None]+draws[1][None, :])**2
    expected = ss.sum(axis=-1).mean()
    common = ss.sum(axis=-1).var()
    independent = (ss[:, :, 0].ravel()[:, None]+ss[:, :, 1].ravel()).var()
    np.testing.assert_allclose(moments(draws), [expected, common, independent], rtol=1e-9, atol=1e-9)


def year_moments(year, data):
    arrays = np.zeros((8, 6, 7, len(data)))
    for k, blocks in enumerate(data):
        for j, y in blocks.items():
            arrays[j, :, :, k] = y.reshape(6, 7)/(U*len(blocks))
    draws = []
    for a in arrays:
        for d in range(7):
            w = .2 if (d+date(year, 1, 1).weekday()) % 7 < 5 else -.5
            draws.append((a[J, d]-a[I, d])*w/2)
    return moments(draws)


def report(split, omit=False):
    data = panels(split)
    with open(split+'-sites.csv') as f:
        rows = [r for r in csv.DictReader(f) if not (omit and r['site'].startswith('56-033-'))]
    groups = {}
    for r in rows:
        year = int(r['year'])
        groups.setdefault(year, []).append(data[year, r['site'], int(r['poc'])])
    mu, common, independent = sum(year_moments(year, group) for year, group in groups.items())
    assert abs(mu-sum(float(r['random_mse']) for r in rows)) < 1e-9
    t = sum(float(r['delta'])**2 for r in rows)
    print(split, 'omit county' if omit else 'all', len(rows), 'T, E, R', t, mu, t/mu)
    print('SD common, independent, gap', common**.5, independent**.5, common**.5-independent**.5)
    print('centered T in design SD', (t-mu)/common**.5, (t-mu)/independent**.5)
    excess = sorted([(float(r['delta'])**2-float(r['random_mse']), r['year'], r['site'])
                     for r in rows], reverse=True)
    print('largest excesses', excess[:2], 'share', sum(r[0] for r in excess[:2])/(t-mu))


if __name__ == '__main__':
    check()
    report('development')
    report('holdout')
    report('holdout', True)
