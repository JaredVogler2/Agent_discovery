# What translation can and cannot explain

Consider n equal-area cells and their daily deviations from cell-specific thresholds. Call a cell hot whenever its deviation is strictly positive. If the mean deviation is positive on five consecutive days then some cell is hot each day. When every deviation is nondecreasing, any cell hot on day one remains hot throughout. When every deviation is nonincreasing, use the last day instead. This rules out a single monotone front crossing a row in one direction under those conditions. It also rules out constant spatial masks, regardless of changing magnitudes. It does not cover arbitrary moving fronts with time-varying thresholds or gradients.

A finite warm feature has two edges. Take a rectangular pulse of width w days arriving h days later at each successive cell. Let all cells have deviation 2n−2k+1 during the pulse and 1−2k otherwise. With m simultaneous hot cells the mean is 2m−2k+1. Thus it is positive exactly at occupancy m≥k. Multiplication by any positive scale gives the same decision.

The static control h=0 heats all cells together for w days. If h≥1, the active cells at any time have consecutive indices. A block starting at i of k consecutive indices is hot from day (i+k−1)h through day ih+w−1. This interval has length D=max(0,w−(k−1)h). Every time with positive mean belongs to at least one such interval. The n−k+1 possible intervals start h days apart. If D<h they are empty or separated by a gap, so the longest run has length D. Otherwise they overlap or abut and give one run of length D+(n−k)h = w+(n−2k+1)h. Reversal of direction preserves durations.

[Simulation](pulse.py) agreed on [all 8,424 cases](pulse.csv). For six cells and w≤4 days the [maximum durations](pulse.txt) for k=1,…,6 over h=0,…,8 were 24, 10, 5, 4, 4 and 4 days. These are also maxima for unrestricted nonnegative integer h because h>4 can produce only disjoint intervals. In particular at k=2, w=4, h=2 a ten-day episode occurs with two cells hot on each qualifying day. Individual cells have positive deviation on four days each. The identical static pulse lasts four days.

An equivalent identity for observations is worth checking first. Write A for the sum of the measurements, Q for the percentile threshold of the sum, and P for the sum of cell thresholds. Then A−Q = (A−P)+(P−Q). A coarse daily exceedance can arise with A≤P if P>Q. In that case staggering is unnecessary. Requiring A>P on every day removes this explanation alone. Staggered positive masks are necessary for an episode passing the support and isolation checks, but they cannot identify advection. Time-varying local thresholds alone can move a hot mask over an unchanging field.

## Inverting daily masks under a constant-speed hypothesis

The [fractional extension](extension.md) uses a translating interval [a+ih,b+ih) of duration W=b−a in [1,4]. Its observed mask at day t has bit i set if that interval contains t. Seek all signed delays h in [−8,8]. A single gap inside an active cell's run is fatal.

For each active cell i the first observed hot time f implies a ≤ f−ih. Unless f is the first sampled day, a > f−1−ih. Likewise the last hot time l implies b > l−ih and, unless censored, b ≤ l+1−ih. A never-hot cell must end by day zero or start strictly after the last day D−1. An interior gap between sample times cannot hide a full interval of length ≥1. Each branch of these alternatives gives two intervals

```
L < a ≤ U    and    M < b ≤ V
```

where lower bounds are maxima of affine functions of h and upper bounds are minima. Missing bounds extend to infinity. The exact test is

```
L < U,    M < V,    L+1 < V,    M < U+4.
```

Necessity follows by the width limits. For sufficiency set a=min(U,V−1) and b=min(V,a+4) whenever there is an active sample. Then a>L, b>M and 1≤b−a≤4. If all samples are cool place the entire pulse before the first day. Expanding each comparison into all lower-line versus upper-line comparisons leaves strict scalar linear inequalities in h. Only domain endpoints can be included, so rounding delay endpoints to whole days is unsafe.

The [direct checker](fractional.py) tests all branches. Independently at fixed h one may sort the times t−ih and their translates by −1 and −4. Testing a at every wall and between consecutive walls enumerates all possible orderings of the two moving bounds a+1 and a+4 among sample times. For each a use b=a+1, a+4 and every sample time in between. An open gap between candidate b values has the same membership as its right endpoint. The ordering changes with h only where shifted sample lines cross. For n=3, D=4 there are 25 critical delays including domain endpoints and 24 open gaps. All 200,704 mask-by-probe comparisons agreed. Of 4,096 masks, 301 have one feasible delay component and 30 have two. All others are infeasible.

### Additional deduction after seeing the counts

One can avoid exponential branching even for many never-hot cells. A cell is observed at least once exactly when a+ih ≤ D−1 and b+ih > 0. For sufficiency take the first integer at or after the later of zero and the left endpoint and use W≥1. Consequently the active cell indices form a contiguous block. For h≥0 an inactive cell to its left must have ended and one to its right must not yet have begun. For h≤0 exchange the roles. Thus at most two branches suffice and each gives an interval. Testing the nearest inactive neighbor on either side suffices. This gives a direct O(nD+n²) procedure, with exact arithmetic understood.

Even the sign is forced in an occupied five-day event. Let i be hot on day 0, j hot on day D−1. Since a+ih≤0, b+jh>D−1 and W≤4, we have (j−i)h>D−1−W≥0 for D≥5. Every initial hot cell must therefore be strictly on the same side of every final hot cell. If any solution exists the sign and one interval of possible delays are determined. The slope magnitude generally remains uncertain.

On the [810 eligible five-day masks](handoffs.csv) over three cells there were 126 compatible real-delay and 54 compatible integer models. Of 150 with three ordered distinct onsets, 60 fit the real model and 20 fit the integer model. The pattern 1,1,2,2,6 fits exactly for h in (2,3), with a=−1, b=2 and h=5/2 a witness. The ordered pattern 1,1,1,2,4 cannot fit. Cell zero being hot at day zero and through day two requires W>2, whereas the middle cell observed only on day three and cool on days two and four requires W<2. Neither pattern proves motion in an ocean.
