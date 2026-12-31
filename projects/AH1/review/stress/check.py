"""Independent continuous feasibility test for AH1. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import inf
from random import Random

SEED = 94520317


# A matrix entry D[i,j] encodes t_i - t_j <= c by 2*c and < c by 2*c-1.
# The last variable is the constant zero. All finite inputs have integer units.
def plus(a, b):
    return a + b + (a & b & 1)


def initial(box, steps):
    n = len(box)
    d = [[inf] * (n+1) for _ in range(n+1)]
    for i in range(n+1):
        d[i][i] = 0
    for i, (lo, hi) in enumerate(box):
        d[i][n], d[n][i] = hi, -lo
    for i, (lo, hi) in enumerate(steps):
        d[i+1][i], d[i][i+1] = hi, -lo
    for k in range(n+1):
        for row in d:
            delta = row[k]
            for j, x in enumerate(d[k]):
                if delta+x < row[j]:
                    row[j] = delta+x
    if any(d[i][i] < 0 or inf in d[i] for i in range(n+1)):
        raise ValueError("Need feasible, anchored test inputs")
    return tuple(tuple(2*x for x in row) for row in d)


def constrain(d, i, j, b):
    """Close a single added edge by considering paths through it once."""
    if d[i][j] <= b:
        return d
    if plus(d[j][i], b) < 0:
        return None
    out = []
    for row in d:
        u = plus(row[i], b)
        if u >= row[j]:
            out.append(row)
        else:
            out.append(tuple(min(old, plus(u, v)) for old, v in zip(row, d[j])))
    return tuple(out)


def branches(d, i, stage):
    """Disjoint branches, split by the first false comparison, then all true."""
    s, q, w, strict = stage
    for k in range(1, w+1):
        a, b = (0, k) if s == 1 else (k, 0)
        limit = 2*(q[i+k]-q[i])-strict
        no = constrain(d, b, a, -limit-1)
        if no is not None:
            yield False, no
        d = constrain(d, a, b, limit)
        if d is None:
            return
    yield True, d


def drop(d):
    # In a closed matrix, deleting a row and column gives exact projection.
    return tuple(row[1:] for row in d[1:])


def enumerate_reports(box, steps, stages, start, end):
    @lru_cache(None)
    def solve(i, j, d):
        # Keep one trace of closed matrices per attainable tuple of hits.
        if i > end or j == len(stages):
            return {(): (d, None)}
        possible = {}
        for hit, part in branches(d, i, stages[j]):
            for tail, trace in solve(i+1, j+hit, drop(part)).items():
                result = (i,)+tail if hit else tail
                possible.setdefault(result, (part, trace))
        return possible

    d = initial(box, steps)
    prefix = []
    for _ in range(start):
        prefix.append(d)
        d = drop(d)
    outcomes = solve(start, 0, d)
    solve.cache_clear()
    return outcomes, prefix


def replay(trace, prefix, box, steps, stages, start, end):
    # Reverse each projection using exact midpoints of extendible intervals.
    matrices = prefix.copy()
    while trace:
        d, trace = trace
        matrices.append(d)
    x = [Fraction(0)]
    for d in reversed(matrices):
        while len(x) < len(d):
            k = len(d)-len(x)-1
            lower = max(t - ((d[j][k]+1)//2) for j, t in enumerate(x, k+1))
            upper = min(t + ((d[k][j]+1)//2) for j, t in enumerate(x, k+1))
            x.insert(0, (lower+upper)/2)
    x.pop()
    assert len(x) == len(box)
    assert all(l <= t <= h for (l, h), t in zip(box, x))
    assert all(l <= v-u <= h for (l, h), u, v in zip(steps, x, x[1:]))
    hits = []
    for i in range(start, end+1):
        if len(hits) == len(stages):
            break
        sign, offset, w, strict = stages[len(hits)]
        here = sign*x[i]+offset[i]
        nxt = min(sign*x[k]+offset[k] for k in range(i+1, i+w+1))
        if (here < nxt if strict else here <= nxt):
            hits.append(i)
    return tuple(hits), x


def greedy(box, steps, stages, start, end):
    # Compute the marginals separately with forward and backward reachability.
    low, high = map(list, zip(*box))
    for i, (l, h) in enumerate(steps):
        low[i+1] = max(low[i+1], low[i]+l)
        high[i+1] = min(high[i+1], high[i]+h)
    for i in reversed(range(len(steps))):
        l, h = steps[i]
        low[i] = max(low[i], low[i+1]-h)
        high[i] = min(high[i], high[i+1]-l)
    cuts, ties = [], 0
    for s, q, w, strict in stages:
        lower = [s*t+z for t, z in zip(low if s == 1 else high, q)]
        upper = [s*t+z for t, z in zip(high if s == 1 else low, q)]
        for b in range(start, end+1):
            u, l = min(upper[start:b+1]), min(lower[b+1:b+w+1])
            ties += u == l
            if (u < l if strict else u <= l):
                cuts.append(b)
                start = b+1
                break
        else:
            break
    return tuple(cuts), ties


def exhaustive():
    # Every box vector and schedule on a fixed asymmetric six-site design.
    steps = ((-2, 1), (-1, 2), (-2, 1), (-1, 2), (-3, 1))
    transforms = ((-1, (0, 0, 1, 1, 2, 2)),
                  (+1, (0, 1, 0, 1, 1, 2)),
                  (-1, (0, -1, 0, 0, 1, 0)))
    for box in product(((0, 0), (0, 2), (1, 1)), repeat=6):
        for schedule in product(((1, 0), (1, 1), (2, 0), (2, 1)), repeat=3):
            stages = tuple(t+pair for t, pair in zip(transforms, schedule))
            yield box, steps, stages, 1, 5-max(w for w, _ in schedule)


def random_cases(count):
    rng = Random(SEED)
    pick = rng.choice
    for trial in range(count):
        n = rng.randint(6, 17)
        scale = pick((1, 4, 10**8))
        # Drift and large translations can obscure one-unit slack numerically.
        t = [pick((0, 10**48, -10**48))]
        steps = []
        for _ in range(n-1):
            l = rng.randint(-8, 4)*scale
            h = l+pick((2, 3, 4*scale, 9*scale, 16*scale))
            steps.append((l, h))
            t.append(t[-1]+pick((l, h, (l+h)//2, rng.randint(l, h))))
        widths = (0, 0, 1, 2*scale, 9*scale, inf)
        box = [(v-pick(widths), v+pick(widths)) for v in t]
        anchor = rng.randrange(n)
        box[anchor] = (t[anchor]-rng.randrange(4), t[anchor]+rng.randrange(4))
        sign = pick((-1, 1))
        stages = []
        for j in range(rng.randint(2, 8)):
            q = [pick((0, -10**60, 10**60))]
            for i, (l, h) in enumerate(steps):
                left, right = sorted((-sign*l, -sign*h))
                tie = -sign*(t[i+1]-t[i])
                dq = pick((left+1, right-1, tie, tie, rng.randrange(left+1, right)))
                q.append(q[-1]+max(left+1, min(right-1, dq)))
            w = pick((1, 1, 2, 3, 4, min(n-2, 7))) if trial % 3 else 1
            stages.append((sign, tuple(q), w, rng.randrange(2)))
            sign = -sign
        end = n-1-max(st[2] for st in stages)
        start = rng.randint(0, min(3, end-1))
        yield box, steps, stages, start, rng.randint(max(start, end-2), end)


def check(cases):
    counts = Counter()
    for number, args in enumerate(cases, 1):
        box, steps, stages, start, end = args
        assert all(a[0] != b[0] for a, b in zip(stages, stages[1:]))
        for s, q, w, strict in stages:
            assert w > 0 and end+w < len(box)
            for i, (lo, hi) in enumerate(steps):
                left, right = sorted((s*lo, s*hi))
                assert left < q[i]-q[i+1] < right
        reports, prefix = enumerate_reports(*args)
        cuts, ties = greedy(*args)
        guaranteed = min(map(len, reports))
        maxima = tuple(max(h[j] for h in reports) for j in range(guaranteed))
        if cuts != maxima or cuts not in reports:
            raise AssertionError((number, args, cuts, maxima, sorted(reports)))
        hits, path = replay(reports[cuts], prefix, *args)
        assert hits == cuts, (number, args, cuts, hits, path)
        counts['instances'] += 1
        counts['reports'] += len(reports)
        counts['tied_comparisons'] += ties
        counts['complete'] += len(cuts) == len(stages)
        counts['live_failed_suffix'] += len(cuts) < len(stages) and (not cuts or cuts[-1] < end)
        counts['joined_failed_suffix'] += len(cuts) < len(stages) and bool(cuts) and cuts[-1] < end
        counts['adjacent_cuts'] += any(b == a+1 for a, b in zip(cuts, cuts[1:]))
        counts['fractional_replay'] += any(t.denominator > 1 for t in path)
        counts['max_joined_hits'] = max(counts['max_joined_hits'], len(cuts))
    print(' '.join(f'{key}={value}' for key, value in counts.items()))


def controls():
    # Each deliberately violates one hypothesis. Both must expose a mismatch.
    same_sign = ([(0, 0), (-1, 1), (0, 2), (1, 1), (2, 2), (2, 2)],
                 [(-1, 1)]*5, [(1, (0,)*6, 2, 0), (1, (0,)*6, 2, 1)], 0, 3)
    no_straddle = ([(0, 2), (1, 3)], [(1, 1)], [(1, (0, 0), 1, 0)], 0, 0)
    for name, case, prediction, actual in [
            ('same_sign', same_sign, (1, 3), [(0, 1), (0, 2), (0, 3), (1, 2)]),
            ('no_straddle', no_straddle, (), [(0,)])]:
        reports, prefix = enumerate_reports(*case)
        cuts, _ = greedy(*case)
        assert cuts == prediction and sorted(reports) == actual and cuts not in reports
        for hits, trace in reports.items():
            assert replay(trace, prefix, *case)[0] == hits
        print(f'excluded {name} greedy={cuts} attainable={sorted(reports)}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with Python assertions enabled')
    print('Exhaustive')
    check(exhaustive())
    print(f'Random seed={SEED}')
    check(random_cases(4000))
    controls()
    print('PASS')
