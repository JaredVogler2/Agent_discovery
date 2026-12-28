# Conditional projection theorem

Suppose we know individual retained vectors, the number n of additional positive speeds and a prevailing sector m for all observations. The n bearings are arbitrary. Positive speeds are a known multiset or independently allowed anywhere in (0,c]. Use equally spaced sectors including their lower endpoint and excluding their upper, numbered clockwise from 0. Lowest index breaks count ties. For bearing θ use the coordinates (cos θ, sin θ), measuring angle clockwise from north. Negating both resultants to convert wind-from to transport bearings preserves their angular difference.

## Reducing a turn to two linear projections

Let the retained resultant R have length r>0 and bearing β. For 0<α≤90°, a nonzero completed resultant lies more than α from R precisely when it projects positively on at least one normal of bearings β ± (90°+α). Indeed the closed cone is the intersection of the two nonpositive half-planes, and the origin does not give a strict turn. Each retained projection is −r sin α. Without a sector constraint all additional winds can point along the normal, so their supremum is the sum of their maximum speeds. Compute the conditional supremum separately for each normal. Positivity of either is sufficient because the event is a union.

## Best projection at fixed winner count

Fix a unit normal. Sector j has a score s_j equal to the cosine of the shortest angular distance from the normal to the closed sector. With free positive speeds replace negative scores by zero, because arbitrarily small speeds can meet the count constraints. Use weights w_1≥...≥w_n>0 equal to sorted speeds or all c in the free case. These scores give suprema even at excluded endpoints. Any finite selection of limiting bearings and speeds can be approximated simultaneously without changing sector memberships.

Write a_j for retained sector counts and δ_j=1 for j<m and 0 otherwise. For final winning count q, exactly h=q−a_m hidden bearings must enter m. Each other sector may take any number from 0 through q−a_j−δ_j. Hence the feasible integer interval is

    max(max_j(a_j + δ_j), ceil((sum a_j + n + m)/K)) ≤ q ≤ a_m+n.

The ceiling comes from the sum of capacities and the m stricter competitors. Because every competitor capacity permits all integers down to zero, total capacity suffices. An empty interval rejects the supplied winner.

For this q include the h required copies of s_m. Take n−h copies from the other sectors in descending order of score, respecting capacities. Replacing an optional lower score by an available higher one cannot hurt a positive-weight sum. Match the resulting n scores to the n weights in descending order. Swapping an inversion increases the objective by the product of two nonnegative differences. This gives the sharp supremum F(q) of the added projection.

## Why the count search is logarithmic

Sort sectors once in descending score order, breaking score ties arbitrarily. For each prefix P let C_P(q) be the sum of optional capacities there (always excluding m). The optimal selection above places exactly

    L_P(q) = min(n, h+C_P(q))       if m belongs to P
             min(n−h, C_P(q))      otherwise

items in the prefix. Each expression is the minimum of two affine functions and thus concave. Let W(x) be the piecewise linear interpolation of the prefix sums of the weights at integer x from 0 to n. It is nondecreasing and concave. By summing score differences for the ranked sectors,

    F(q) = s_(K) W(n) + sum_{i=1}^{K−1} (s_(i)−s_(i+1)) W(L_{P_i}(q)),

where P_i contains the first i ranked sectors. Composition with W preserves concavity, and every coefficient of a nonconstant term is nonnegative. This defines a concave extension agreeing at every feasible integer. In particular first differences cannot increase. Compare adjacent midpoints to find a maximum by binary search, including flat tops.

Given sorted weights and prefix sums, evaluating q costs O(K) time by walking the sector order. Per normal, sorting the scores and searching the interval costs O(K log K + K log(n+1)) time after O(n log n) preprocessing of exact speeds. For a common bound W(x)=cx, so preprocessing need not depend on n. The reference code expands equal weights for simplicity. Supplying all hidden sector counts instead fixes the entire slot multiset, leaving only the sorted pairing. No probabilistic assumption is used.

## Scope

This is a continuous-bearing worst case. Recorded integer bearings, repeated directions, serial dependence, known calm mechanisms or physical speed floors can constrain possible completions further. A strictly negative margin excludes a strict turn even under arbitrary dependence. A positive margin constructs a hypothetical explanation in this model. A zero resultant has no defined direction and is never counted as a strict turn. The empirical check omits degenerate actual vectors and sets aside near-zero computed margins.

## Extra releases and comparisons

For a tag based on the suppressed mode alone, set all a_j to zero in the count conditions and retain the actual R separately. For a known histogram, use its fixed sector slots directly. Equal-width bins on the circle must be rotated together with the normal when applying a change of sector origin.

For the controls based on the suppressed resultant H, write D=n c and (x,y) for its coordinates normalized by D along and transverse to R. The possible set is the unit disk up to closure. For any nonzero point assign each missing wind one nth of H. Zero can be approached. The maximum of the two extra projections at 45° equals D (|y|−x)/√2. With a transverse bin only, set x=−√(1−y²), and try the bin endpoints and ±1/√2 if included. With an axial bin only, set |y|=√(1−x²) and try the endpoints and −1/√2 if included. With a magnitude bin use its upper radius in either outward direction. With a geographic octant apply the sector cosine rule with bound D, enlarged by the registered tiny disk for numerical zeros. These bounds are specialized to the release available in each comparison. Knowing individual speeds would generally shrink the disk.

The reference code snaps scalar bin indices only within 1e−12 of integers. Projection values are checked directly against the observed suppressed vectors with tolerance 1e−7 tenths of m/s. A tag of a different type can exclude different cases even at the same bit count. There is no distribution-free guarantee that one of these summaries dominates every other.
