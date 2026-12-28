# Independent K2 review · 2026-12-28 UTC

Before assessment I read only protocol.md and histograms.csv. Run `python3 -B projects/K2/review_check.py` from the repository root with assertions enabled. My [alternative calculation](review_check.py) uses integer bisection against the minimum and maximum possible moment for each proposed marginal mass. This avoids the proposed closed-form divisions. All 32 input histograms cover integer percentages 0..100 with no duplicate fields and consistent total weights within each hemisphere.

For any fixed masses in disjoint concentration classes, allocating each unit its class minimum gives the lowest attainable numerator. Increase units by whole points up to their class maxima until reaching the desired sum. This fills every intermediate integer. Both attainable extremes decrease with the proposed below-80 count in the unresolved band, so the feasible count set is an integer interval. For local T only, the exterior groups are unconstrained beyond their mass and band. If S is also known, the exterior sum S−T must be attainable, a test independent of the split in the band. The explicit assignment uses independent units. It cannot establish sharpness for geographically fixed unequal cells.

I compared the full integer sets in 8,160 reduced-domain groups including repeated aggregate signatures at each width. All matched. Every observed mass fell within its bounds. The local numerator recovered the mass exactly at δ=1. All eight primary changes admit both directions from aggregate releases alone. With δ=5 the global numerator changed no bracket endpoint at any of the 16 primary date-hemisphere observations, while the local numerator narrowed every one. But the number of identified signs at that width stayed at one of eight.

|Change ending year|Weighted global signs at δ=1 through 10|Weighted local signs at δ=1 through 10|
|---|---|---|
|2007|7 6 4 3 1 1 1 0 0 0|8 7 6 4 3 1 1 1 0 0|
|2008|7 6 3 1 1 1 1 1 1 1|8 7 5 4 1 1 1 1 1 1|
|2009|5 4 3 2 2 2 1 1 1 1|8 5 4 3 2 2 2 2 1 1|

The bracket-only sign counts coincide with the global sign counts on these rows. At δ=4 in 2008 the local score identifies four signs versus one, confirming strict improvement beyond δ=1. Equal-cell weighting changes the 2008 local score at δ=3 from five to six and the 2009 local score at δ=8 from two to one. There was one equal-cell boundary tie at δ=9 in the 2007 control, and none in the weighted checks.

The empirical audit is conditional on the supplied histograms. I have not independently checked coordinate transformations, projection areas, masks, sensor transitions, file retrieval or temporal representativeness. No sensor attribution follows. An exact sum over a narrow band can require extra precision to report, so equality in the number of summaries does not establish equal byte cost or equal measurement uncertainty.
