# AH1 independent continuous stress test

**Result.** No in-scope counterexample appeared in 50,656 feasible chains. For every instance the cuts gave the sharp deadlines, and a single feasible profile attained the entire cut list without any further hit. This is a finite search for errors in the theorem at `05a4a34e9f6a4c0e7154514f4ebaf8c4fdb4ca32`.

## What the oracle checks

I built the oracle from the plan and protocol before reading the submitted proof and verification script. Following comparison, I replaced an overlapping tiny design and changed the same-sign control. The final run uses no saved answers, solver library or repository code.

For each stage and site, split the possible real profiles into disjoint branches according to the first failed comparison in that window, plus one branch for a hit. Store tight bounds on pairwise differences, with a bit indicating a strict inequality. A negative cycle or a zero cycle containing a strict edge rules out a branch. After closure, deleting the scanned variable gives the exact feasible projection onto the remaining variables. Any point in that projection extends back because each lower bound lies below every upper bound, allowing equality only when both bounds permit it. The recursion retains a trace for each distinct ordered hit tuple.

Let `g` be the shortest tuple length across all branches. These first `g` hits are guaranteed. Compute their coordinatewise maxima over all tuples. Require the greedy vector to equal those maxima and itself occur as a **complete** tuple. The second check demands a joint realization with no later hit. Extend its trace backward with rational midpoints and replay boxes, increments and the ordered scan. No finite-grid sufficiency assumption enters this test.

## Results

| Measure | Six-site factorial | Seeded random |
| --- | ---: | ---: |
| Instances | 46,656 | 4,000 |
| Attainable tuples summed over instances | 117,089 | 119,088 |
| All stages forced | 9,153 | 245 |
| At least one pair of adjacent cuts | 24,795 | 340 |
| Missing stage with candidates remaining | 23,739 | 3,257 |
| Same, after at least one cut | 19,899 | 1,436 |
| Equal running and forward minima tested | 57,423 | 1,729 |
| Replayed trajectory with a noninteger coordinate | 24,931 | 3,950 |

The factorial sweep crosses all six-site box vectors from `[0,0]`, `[0,2]`, `[1,1]` with all three-stage width and tie schedules from widths 1 and 2 and both tie rules. Search starts at 1. The signs are −, +, − with asymmetric step intervals and three distinct offset vectors. Random chains of length 6–17 use 2–8 stages, variable starts and horizons, variable offsets, narrow slack, large translations, partial or missing bounds and a bounded anchor. The generator plants a feasible walk. Exhaustiveness applies only to the specified factorial family.

## A control isolating the join

Use two **same-sign** forward minima, both of width 2, weak then strict, with start 0, horizon 3 and steps in `[-1,1]`. Take boxes `{0}, [-1,1], [0,2], {1}, {2}, {2}`. The attainable pairs are (0,1), (0,2), (0,3) and (1,2). Greedy gives (1,3). Both deadlines are individually sharp, but they cannot be attained together.

The profile (0,1,1,1,2,2) gives (0,3), and (0,−1,0,1,2,2) gives (1,2). A first hit at 1 requires the weak test to fail at 0, forcing the second temperature below zero since the third is nonnegative. The third temperature must then be below 1 by the step cap, forcing a strict hit at 2. This control violates alternation. A separate two-site control violates strict straddling and defeats the necessity test.

I found no gap in the proof's join. In the current coordinates the cut permits moving from the cut value to the next lower endpoint. The sign flip makes precisely that physical value the next stage's upper endpoint, even when the offsets change. The experiment does not test field preprocessing, earliest hits, endpoint-only restarts or priority.

## Reproduce

Run in this directory with standard Python and assertions enabled. The recorded run used CPython 3.12.16 and Python random seed 94520317.

```sh
python3 check.py | diff -u output.txt -
```
