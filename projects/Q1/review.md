# Continuous terrestrial readings under the outer model

After the investigator reported no primary candidate, the lead tested a stronger condition. This is a post hoc proof with a finite computational check. It covers **every real terrestrial reading from 600 to 11,500**, including readings off the five-year grid. It applies to the [registered](protocol.md) outer uncertainty model with 20-year lab boxes and the exact two calibration versions. It makes no claim for smaller error bars.

## Why annual boxes suffice here

At calendar time t let I(t)=[A(t)−s(t)−20,A(t)+s(t)+20] and J(t)=[B(t)−r(t)−20,B(t)+r(t)+20]. For a fixed terrestrial reading x the possible uncorrected marine readings form the union of J(t) over x in I(t).

Every source knot is an integer year. The four bounds interpolate linearly on each annual segment. The checker verifies I(t) and I(t+1) overlap at each consecutive pair of integer times. The union of those two intervals thus contains every intermediate I. Whenever an intermediate time is feasible for x, at least one endpoint is feasible too. Linear inequalities ensure that the whole path to that endpoint stays feasible. The marine values along that path form a connected set because the two bounds vary continuously.

It remains to connect the endpoint boxes. Sweep x across all lower and upper endpoints of the annual I boxes. The set of admissible integer times is constant on each open cell. At each event add entering times before testing and remove exiting times afterward, respecting closed intervals. Sort the corresponding J boxes by lower bound, checking each lower bound against the running upper maximum. Across all 27,341 cells and event points intersecting the target range, the annual union was always empty or connected. Each intermediate contribution touches this union by the preceding argument. The full marine projection is compact and therefore empty or one closed interval.

## Consequence

Reflection and translation by the marine reading preserve intervals. If nominal pairwise correction sets intersect then the larger outer sets intersect pairwise. Their largest lower endpoint cannot exceed their smallest upper endpoint. Hence there is a common outer correction. The protocol requires strict ordering of the entire outer calendar supports, so the three witnesses automatically respect chronology. This last implication can fail with additional dependence constraints. In particular this calculation allows separate excursions within the pointwise bands.

After fetching [inputs](retrieve.py), run `python3 -B connect.py` from this directory. The [result](connect.txt) uses integer arithmetic scaled separately for the two curves, checks both SHA-256 hashes, and requires no third-party packages.
