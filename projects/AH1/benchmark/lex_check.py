"""Check conditional latest hits for arbitrary signs against exact enumeration.

Run python3 benchmark/lex_check.py from projects/AH1. Standard library only.
All input units are integral. Feasible profiles range over the reals.
"""
import importlib.util
import json
from collections import Counter
from math import inf
from pathlib import Path
from random import Random

ORACLE = Path(__file__).resolve().parents[1] / 'review' / 'stress' / 'check.py'
spec = importlib.util.spec_from_file_location('stress_check', ORACLE)
oracle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(oracle)
SIGN_SEED = 40196
COUNT = 2500


def envelopes(box, steps):
    """Project the base chain forward, then backward."""
    low, high = map(list, zip(*box))
    for i, (l, h) in enumerate(steps):
        low[i+1] = max(low[i+1], low[i]+l)
        high[i+1] = min(high[i+1], high[i]+h)
    for i in reversed(range(len(steps))):
        l, h = steps[i]
        low[i] = max(low[i], low[i+1]-h)
        high[i] = min(high[i], high[i+1]-l)
    return low, high


def scan(box, steps, stages, a, horizon):
    """Project the set of delayed starts at each successive conditional cut.

    Encode a lower endpoint v by 2*v + open, an upper by 2*v - open.
    For integral endpoints an interval is nonempty exactly when lo <= hi.
    Reflection negates and swaps both codes, preserving their openness.
    """
    low, high = envelopes(box, steps)
    start = (2*low[a], 2*high[a])
    hits = []
    for s, q, w, strict in stages:
        if a > horizon:
            break
        floor = [s*x+c for x, c in zip(low if s > 0 else high, q)]
        ceiling = [s*x+c for x, c in zip(high if s > 0 else low, q)]
        down = [-min(s*l, s*h)+q[i]-q[i+1] for i, (l, h) in enumerate(steps)]
        up = [max(s*l, s*h)-q[i]+q[i+1] for i, (l, h) in enumerate(steps)]
        assert min(down+up) > 0
        lo, hi = sorted(s*x+2*q[a] for x in start)
        # Through b-1, [lo,hi] in this encoding is exactly Q.
        for b in range(a, horizon+1):
            m = min(ceiling[a:b+1])
            f = min(floor[b+1:b+w+1])
            next_lo = max(lo, 2*f+(1-strict))
            if (m < f if strict else m <= f) or next_lo > hi:
                break
            lo = next_lo
        else:
            break
        if b > a:
            # r >= inf(Q)-D, and r <= sup(Q) with equality excluded
            # for weak hits or when the upper end of Q is open.
            lo = max(2*floor[b], lo-2*sum(down[a:b]))
            if not strict and hi % 2 == 0:
                hi -= 1
            hi = min(2*ceiling[b], 2*min(ceiling[a:b])-(1-strict), hi)
        assert lo <= hi
        lo = max(2*floor[b+1], lo-2*down[b])
        hi = min(2*ceiling[b+1], hi+2*up[b])
        assert lo <= hi
        start = sorted(s*(x-2*q[b+1]) for x in (lo, hi))
        hits.append(b)
        a = b+1
    return tuple(hits)


def upper_scan(box, steps, stages, a, horizon):
    """Dates only. Carry one supremum and its inclusion bit.

    A code 2*h means an attained bound h. A code 2*h-1 means
    an unattained bound h. All endpoint values are integral here.
    """
    low, high = envelopes(box, steps)
    prior = None
    hits = []
    for s, q, w, strict in stages:
        if a > horizon:
            break
        def L(i):
            return s*(low if s > 0 else high)[i]+q[i]
        def U(i):
            return s*(high if s > 0 else low)[i]+q[i]
        if prior != s:  # first stage, or a reversal
            start = 2*U(a)
        else:
            start += 2*(q[a]-prior_q[a])
        m = start
        for b in range(a, horizon+1):
            before = m
            m = min(m, 2*U(b))
            barrier = min(L(j) for j in range(b+1, b+1+w))
            if m < 2*barrier + int(not strict):
                break
        else:
            break
        # Before the cut we can approach, but for weak hits cannot
        # attain, the smaller of the start bound and the old minimum.
        r = start if a == b else min(2*U(b), before - int(not strict and before % 2 == 0))
        up = max(s*v for v in steps[b]) + q[b+1]-q[b]
        start = min(2*U(b+1), r+2*up)
        hits.append(b)
        prior, prior_q, a = s, q, b+1
    return tuple(hits)


def check_case(args, counts):
    stages = args[2]
    reports, prefix = oracle.enumerate_reports(*args)
    # A missing next stage ranks later than every finite next hit.
    best = max(reports, key=lambda x: x+(inf,)*(len(stages)-len(x)))
    got = scan(*args)
    assert upper_scan(*args)==got
    if got != best:
        raise AssertionError((args, got, best))
    assert oracle.replay(reports[got], prefix, *args)[0] == got
    counts['instances'] += 1
    counts['same_sign_neighbors'] += any(s[0] == t[0] for s, t in zip(stages, stages[1:]))
    counts['two_or_more_hits'] += len(got) >= 2
    counts['different_from_unconditional_greedy'] += got != oracle.greedy(*args)[0]
    counts['shorter_report_possible'] += any(len(z) < len(got) for z in reports)
    return got, sorted(reports)


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    choices = Random(SIGN_SEED)
    counts = Counter()
    for box, steps, stages, start, end in oracle.random_cases(COUNT):
        # Negating the entire stage retains strict straddling of zero.
        schedule = []
        for s, q, w, strict in stages:
            flip = choices.choice((-1, 1))
            schedule.append((s*flip, tuple(flip*x for x in q), w, strict))
        check_case((box, steps, schedule, start, end), counts)
    control = ([(0, 0), (-3, 3), (0, 6), (3, 3)], [(-3, 3)]*3,
               [(1, (0, 0, 0, 0), 1, 0), (1, (0, 2, 0, 0), 1, 0)], 0, 2)
    best, reports = check_case(control, Counter())
    assert best == (1, 2) and (0,) in reports
    print(json.dumps({'case_seed': oracle.SEED, 'sign_seed': SIGN_SEED,
                      'random_cases': counts, 'mismatches': 0,
                      'tested': ['interval projection','upper endpoint only'],
                      'control': {'lex_latest': best, 'reports': reports}},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
