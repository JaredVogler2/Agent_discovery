# Continuous terrestrial readings under the outer model

After the investigator reported no primary candidate, the lead tested a stronger condition. This is a post hoc proof with a finite computational check. It covers **every real terrestrial reading from 600 to 11,500**, including readings off the five-year grid. It applies to the [registered](protocol.md) outer uncertainty model with 20-year lab boxes and the exact two calibration versions. It makes no claim for smaller error bars.

## Why annual boxes suffice here

At calendar time t let I(t)=[A(t)−s(t)−20,A(t)+s(t)+20] and J(t)=[B(t)−r(t)−20,B(t)+r(t)+20]. For a fixed terrestrial reading x the possible uncorrected marine readings form the union of J(t) over x in I(t).

Every source knot is an integer year. The four bounds interpolate linearly on each annual segment. The checker verifies I(t) and I(t+1) overlap at each consecutive pair of integer times. The union of those two intervals thus contains every intermediate I. Whenever an intermediate time is feasible for x, at least one endpoint is feasible too. Linear inequalities ensure that the whole path to that endpoint stays feasible. The marine values along that path form a connected set because the two bounds vary continuously.

It remains to connect the endpoint boxes. Sweep x across all lower and upper endpoints of the annual I boxes. The set of admissible integer times is constant on each open cell. At each event add entering times before testing and remove exiting times afterward, respecting closed intervals. Sort the corresponding J boxes by lower bound, checking each lower bound against the running upper maximum. Across all 27,341 cells and event points intersecting the target range, the annual union was always empty or connected. Each intermediate contribution touches this union by the preceding argument. The full marine projection is compact and therefore empty or one closed interval.

## Consequence

Reflection and translation by the marine reading preserve intervals. If nominal pairwise correction sets intersect then the larger outer sets intersect pairwise. Their largest lower endpoint cannot exceed their smallest upper endpoint. Hence there is a common outer correction. The protocol requires strict ordering of the entire outer calendar supports, so the three witnesses automatically respect chronology. This last implication can fail with additional dependence constraints. In particular this calculation allows separate excursions within the pointwise bands.

After fetching [inputs](retrieve.py), run `python3 -B connect.py` from this directory. The [result](connect.txt) uses integer arithmetic scaled separately for the two curves, checks both SHA-256 hashes, and requires no third-party packages.

## Shared marine deviation

Given the three selected synthetic readings and reference 60 before seeing the investigator summary, I checked annual segments with exact fractions in [pair_check.py](pair_check.py). The common multiplier v permits recentering to D=ΔR+60v. Allowing independent residuals up to |r(t)−60| gives a superset. The lower limit is concave and the upper convex on each clipped segment, so their outer extrema occur at endpoints.

The [check](pair_check.txt) gives minimum nominal pair overlap 12033/620 radiocarbon years. Even with the enlarged residuals, the outer two strata restrict D to [−622/55,533/50]. This lies strictly inside the middle gap (−517/25,103/5). The witnesses remain chronologically separated. This verifies the existence example under the [shared model](shared-plan.md), without checking optimality over all candidate triples. The assumption about how marine uncertainty varies changes the conclusion. No regional measurements are involved.

A lead Crossref bibliographic search for “marine radiocarbon reservoir correction paired terrestrial samples uncertainty correlated calibration reversals” on 2026-12-28 UTC returned among the first six titles [Marine20 guidance](https://doi.org/10.1017/rdc.2022.66) and a [paired sample study](https://doi.org/10.2458/azu_rc.57.18404). These support further reading on assumptions. The metadata screen does not establish priority.

## Spread witnesses

Run `python3 -B witness_check.py` after the spread calculation. Direct substitution into both annual curves verifies all twelve rows, including sample order, caps, a common offset within each scenario and the delay constraint. The four feasible spreads are 787/75, 0, 0 and 0 years in table order. For the coeval ±20 case, the middle stratum requires q at most −217/10 or at least 311/15. The first branch is separated from the first stratum by at least −243/22+217/10. The second branch is separated from the third by at least 311/15−256/25=787/75, the smaller of the two bounds. Thus the first witness is optimal. Nonnegativity settles the remaining three.
