"""Analyze one frozen panel. No stochastic steps."""
from collections import defaultdict
import csv
import datetime as dt
import gzip
from itertools import permutations
from pathlib import Path
import sys
import numpy as np

ANCHOR = {2021: 4, 2022: 5, 2023: 6, 2024: 1}
U = 10**6


def panels(split):
    records = defaultdict(dict)
    with gzip.open(split+'.csv.gz', 'rt') as f:
        rows = csv.reader(f)
        next(rows)
        for yr, site, poc, j, *ys in rows:
            key = int(yr), site, int(poc)
            y = np.array(ys, dtype=float)*U
            assert len(y) == 42 and max(abs(y-y.round())) < 1e-5
            assert int(j) not in records[key]
            records[key][int(j)] = y.round().astype(np.int64)
    return records


def episode(blocks):
    runs = []
    for j, y in sorted(blocks.items()):
        for i in np.flatnonzero(y > 35*U):
            t = j*42 + i
            if not runs or t-runs[-1][-1][0] > 2:
                runs.append([])
            runs[-1].append((t, y[i]-35*U))
    largest = max(runs, key=lambda run: sum(v for _, v in run), default=[])
    return {t//42 for t, _ in largest}


def scores(year, blocks, shift=0):
    x = np.array(list(blocks.values()))
    b = len(x)
    t = np.arange(42)
    dow = (dt.date(year, 1, 1).weekday()+t) % 7
    w = np.where(dow < 5, 2, -5)
    z = x*w
    def contrast(k):
        sel = (t+1-ANCHOR[year]-shift) % k == 0
        assert all(np.bincount(dow[sel]) == 6//k)
        return int(z[:, sel].sum())*k
    a, c, d = map(contrast, [6, 3, 1])
    denom = 60*b*U
    v = (x.reshape(b, 6, 7)/U).var(axis=1, ddof=1)
    random = (v*w[:7]**2).sum()/(200*b*b)
    return [b, a/denom, c/denom, d/denom, (c-a)/denom, random,
            int(a*c < 0), int(abs(c-a) >= denom)]


def summarize(out, label, data):
    _, a, c, d, delta, random, sign, large = np.array(data).T
    rms = lambda y: np.sqrt(np.mean(y*y))
    out.writerow([label, len(a), np.sum(delta**2)/sum(random), rms(delta),
                  np.sqrt(np.mean(random)), int(sign.sum()), int(large.sum()),
                  rms(a-d), rms(c-d)])


def main(split):
    ys = np.array([0., 1., 4., 9., -2., 0.])
    assert abs(np.mean([((a-b)/2)**2 for a, b in permutations(ys, 2)]) - ys.var(ddof=1)/2) < 1e-12
    if split == 'holdout':
        assert Path('development-summary.csv').exists()
    records = panels(split)
    base = {k: scores(k[0], x) for k, x in records.items()}
    with open(split+'-sites.csv', 'w') as f:
        out = csv.writer(f)
        out.writerow('year site poc blocks D6 D3 daily delta random_mse flip large'.split())
        for k, row in base.items():
            out.writerow([*k, *row])
    with open(split+'-summary.csv', 'w') as f:
        out = csv.writer(f)
        out.writerow('test n ratio rms balanced_rms flip large rms6_daily rms3_daily'.split())
        summarize(out, 'primary', list(base.values()))
        for year in sorted({k[0] for k in base}):
            summarize(out, year, [row for k, row in base.items() if k[0] == year])
            for j in range(8):
                summarize(out, f'omit-{year}-{j}', [
                    scores(year, {i: y for i, y in x.items() if i != j})
                    if k[0] == year and j in x else base[k] for k, x in records.items()])
        for st in sorted({k[1][:2] for k in base}):
            summarize(out, 'omit-'+st, [row for k, row in base.items() if k[1][:2] != st])
        for h in range(6):
            summarize(out, f'shift-{h}', [scores(k[0], x, h) for k, x in records.items()])
        summarize(out, 'cap', [scores(k[0], {j: y.clip(max=35*U) for j, y in x.items()})
                               for k, x in records.items()])
        kept = []
        for k, x in records.items():
            lost = episode(x)
            if len(x)-len(lost) >= 2:
                kept.append(scores(k[0], {j: y for j, y in x.items() if j not in lost}))
        summarize(out, 'episode', kept)


if __name__ == '__main__':
    main(sys.argv[1])
