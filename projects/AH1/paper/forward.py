"""Forward construction of the lexicographically latest ordered first hits.

Sites and right endpoints are zero-based. A stage is (s, q, ends, strict).
Its coordinates are s*T[i]+q[i] and its window at i is i+1 through ends[i].
All finite data are integers. Boxes can be unbounded if the chain has finite
tight envelopes. Each transformed step interval must strictly contain zero.

A pair (c, k) represents c + k*epsilon. Python's tuple order compares these
pairs lexicographically. The output substitutes epsilon = 1/(n+1).
"""

from collections import deque
from fractions import Fraction
from math import inf


def envelopes(box, steps):
    """Tight physical bounds by a forward pass and a backward pass."""
    low, high = map(list, zip(*box))
    for i, (lo, hi) in enumerate(steps):
        low[i+1] = max(low[i+1], low[i] + lo)
        high[i+1] = min(high[i+1], high[i] + hi)
    for i in reversed(range(len(steps))):
        lo, hi = steps[i]
        low[i] = max(low[i], low[i+1] - hi)
        high[i] = min(high[i], high[i+1] - lo)
    if any(not -inf < l <= h < inf for l, h in zip(low, high)):
        raise ValueError("Require a feasible chain with finite tight envelopes")
    return low, high


def barriers(floor, ends, start, end):
    """Yield (candidate, forward-window floor minimum) in linear time."""
    pending = deque()
    j = start + 1
    for i in range(start, end+1):
        while pending and pending[0] <= i:
            pending.popleft()
        while j <= ends[i]:
            while pending and floor[pending[-1]] >= floor[j]:
                pending.pop()
            pending.append(j)
            j += 1
        yield i, floor[pending[0]]


def validate(n, steps, stages, start, end):
    if len(steps) != n-1 or not 0 <= start <= end < n-1:
        raise ValueError("Invalid step count or search range")
    for s, q, ends, strict in stages:
        if s not in (-1, 1) or len(q) != n or len(ends) <= end:
            raise ValueError("Invalid sign or stage dimensions")
        previous = 0
        for i in range(end+1):
            if not max(previous, i+1) <= ends[i] < n:
                raise ValueError("Require nonempty windows with nondecreasing ends")
            previous = ends[i]
        for i, (lo, hi) in enumerate(steps):
            lower, upper = (lo, hi) if s == 1 else (-hi, -lo)
            if not lower < q[i] - q[i+1] < upper:
                raise ValueError("Transformed steps must strictly straddle zero")


def solve(box, steps, stages, start, end):
    """Return the finite hit indices and a rational physical witness.

    The first missing stage ends the report. For lexicographic comparisons
    its missing entries have value +infinity. Use a sequence of stages.
    """
    n = len(box)
    validate(n, steps, stages, start, end)
    low, high = envelopes(box, steps)
    # Follow the first stage's upper envelope up to its initial start.
    prefix = high if stages and stages[0][0] == 1 else low
    physical = [(t, 0) for t in prefix]
    hits = []
    a = start

    for stage, (s, q, ends, strict) in enumerate(stages):
        lower, upper = (low, high) if s == 1 else (high, low)
        floor = [s*t+c for t, c in zip(lower, q)]
        ceiling = [s*t+c for t, c in zip(upper, q)]
        decrement = int(not strict)
        t, k = physical[a]
        v = (s*t + q[a], s*k)

        def save(i, x):
            physical[i] = (s*(x[0]-q[i]), s*x[1])

        def advance(i, previous):
            return min((ceiling[i], 0), (previous[0], previous[1]-decrement))

        for i, f in barriers(floor, ends, a, end):
            if i > a:
                v = advance(i, v)
            x = max((floor[i], 0), v)
            save(i, x)
            if v > (f, 0) or (strict and v == (f, 0)):
                continue

            # At the first failed avoidance test the floor cannot lift v.
            assert x == v
            hits.append(i)
            b = i
            break
        else:
            # Complete the last stage's comparison windows on its own path.
            for i in range(end+1, n):
                v = advance(i, v)
                save(i, max((floor[i], 0), v))
            break

        if b == end or stage+1 == len(stages):
            # No remaining test. The old lower envelope is reachable.
            for i in range(b+1, n):
                physical[i] = (lower[i], 0)
            break

        a = b+1
        if stages[stage+1][0] != s:
            # A reversal maps the old floor to the new ceiling.
            physical[a] = (lower[a], 0)
        else:
            lo, hi = steps[b]
            up = (hi if s == 1 else -lo) + q[a] - q[b]
            save(a, min((ceiling[a], 0), (v[0]+up, v[1])))

    witness = tuple(Fraction(t*(n+1) + k, n+1) for t, k in physical)
    return tuple(hits), witness
