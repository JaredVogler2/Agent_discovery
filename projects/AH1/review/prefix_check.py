"""Extra test by the integrating reviewer. Reuses the referee's DBM engine.
Project all failures before a proposed cut. Test the reset edge for every
remaining possible value of x_b, including all fractional interior points.
"""
from collections import Counter
import json
from stress.check import (initial, drop, greedy, branches, exhaustive,
                          random_cases, enumerate_reports)


def xrange_at(d, i, s, q):
    # Return twice the endpoints of the closed hull of feasible x_i.
    lo, hi = -d[-1][i], d[i][-1]
    assert lo % 2 == hi % 2 == 0
    return (lo + 2*q, hi + 2*q) if s == 1 else (-hi + 2*q, -lo + 2*q)


def check(cases):
    totals = Counter()
    for args in cases:
        box, steps, stages, a, end = args
        cuts, _ = greedy(*args)
        if not cuts:
            continue
        all_paths = initial(box, steps)
        for b, stage in zip(cuts, stages):
            s, q, width, strict = stage
            # Only condition on failures in the current stage. Earlier stages
            # could only further restrict these locally admissible paths.
            active = all_paths
            for _ in range(a):
                active = drop(active)
            states = {active}
            for i in range(a, b):
                states = {drop(part) for d in states
                          for hit, part in branches(d, i, stage) if not hit}
            assert states
            lower, _ = xrange_at(all_paths, b, s, q[b])
            reset, _ = xrange_at(all_paths, b+1, s, q[b+1])
            m = min(xrange_at(all_paths, j, s, q[j])[1] for j in range(a, b+1))
            f = min(xrange_at(all_paths, j, s, q[j])[0] for j in range(b+1, b+width+1))
            down, up = sorted(2*(s*r+q[b+1]-q[b]) for r in steps[b])
            assert (m < f if strict else m <= f)
            for d in states:
                # After projection an odd endpoint denotes an open bound.
                # Move outward to the exact endpoint before testing a closed
                # inequality. Sign reversal swaps the two extremes.
                left, right = -((d[-1][0]+1)//2), (d[0][-1]+1)//2
                if s == -1:
                    left, right = -right, -left
                xlo, xhi = 2*(left+q[b]), 2*(right+q[b])
                assert lower <= xlo <= xhi <= m
                assert down <= reset-xhi <= reset-xlo <= up
                totals['projected_states'] += 1
            totals['cut_stages'] += 1
            totals['nontrivial_delays'] += b > a
            totals['distinct_endpoints_possible'] += any(
                -((d[-1][0]+1)//2) < (d[0][-1]+1)//2 for d in states)
            a = b+1
    return dict(totals)


def controls():
    # Tight marginals do not preserve the existence of a full pattern.
    box = [(2,2), (1,2), (0,1), (0,0)]
    stages = [(s,(0,)*4,1,int(s<0)) for s in [1,-1,1]]
    coupled = box, [(-1,1)]*3, stages, 0, 2
    loose = box, [(-3,3)]*3, stages, 0, 2
    d = initial(*coupled[:2])
    assert [xrange_at(d,i,1,0) for i in range(4)] == [(2*a,2*b) for a,b in box]
    assert greedy(*coupled)[0] == greedy(*loose)[0] == ()
    assert (0,1,2) in enumerate_reports(*loose)[0]
    assert (0,1,2) not in enumerate_reports(*coupled)[0]
    # Forcing a descent invalidates the cut test in either tie convention.
    for strict in [0,1]:
        case = ([(0,0),(-2,2),(-4,0),(-1,-1)], [(-4,4),(-4,-2),(-4,4)],
                [(1,(0,)*4,1,strict)], 0, 2)
        assert greedy(*case)[0] == ()
        assert set(enumerate_reports(*case)[0]) == {(0,), (2,)}
    # Substituting only the window endpoint in F gives a false positive.
    x = [0,2,0,0,-1,1]
    assert min(x[:2]) < x[5] and all(x[i] >= x[i+4] for i in (0,1))
    return 'passed'


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    print(json.dumps(dict(controls=controls(), exhaustive=check(exhaustive()),
                          random=check(random_cases(4000))), indent=2, sort_keys=True))
