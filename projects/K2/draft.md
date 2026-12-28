# When global ice area cannot narrow bounds on marginal ice extent

Research note for review · 28 December 2026 · No authorship assigned

## Abstract

A user with access to sea ice extent and area may want to know whether the area of ocean with 15–79% ice concentration increased or decreased. We evaluated that inference after reducing 32 monthly NOAA/NSIDC grids to alternative summaries. Even with two additional extent thresholds bracketing 80%, the global ice area removed no feasible value of marginal ice extent in any of 320 date-by-bracket tests in an integer histogram model. Reporting ice area within the bracket instead always narrowed the interval. With thresholds at 76% and 84%, the local summary identified four of eight interannual change signs compared with one using the global summary. With thresholds at 75% and 85%, each identified only one. The value of the extra information therefore depends on the chosen bracket and observed change. The intervals quantify information lost through aggregation, conditional on the supplied concentrations and mask.

## Motivation

[Rolph, Feltham and Schröder (2020)](https://doi.org/10.5194/tc-14-1971-2020) emphasized that shrinking total extent alone implies no specific change in marginal ice extent and compared bounds across satellite products. Marginal ice width [also varies by season](https://doi.org/10.1002/grl.50928). Wave influence, concentration and variability can define different zones ([Boutin et al. 2022](https://doi.org/10.1098/rsta.2021.0262), [Vichi 2022](https://doi.org/10.5194/tc-16-4087-2022)). We ask a narrower question. For a fixed product and fixed definition, does a global ice-area measurement constrain the ambiguous part of a thresholded extent summary? This is a simple discrete case of [probability bounds from moments](https://doi.org/10.1137/S1052623401399903). The empirical issue is whether the limits actually bind, especially for changes.

## Observations and design

The [registered protocol](protocol.md) fixed the panel and tests before inspecting grid values. We used [Meier et al. (2026), NOAA/NSIDC G02202 Version 6](https://doi.org/10.7265/b18j-z797), monthly packed concentration in integer percentage points. February, May, August and November were sampled in both hemispheres during 2006–2009, avoiding March given a documented 2008 gap. The eight primary differences compare 2008 with 2007 across the F13 to F17 transition. Two sets of same-platform differences compare 2007 with 2006 and 2009 with 2008. These are descriptive comparisons with shared dates. They cannot attribute a difference to instrumentation or climate.

All dates used the common valid ocean mask outside both northern pole holes. Of 67,403 northern ocean cells, 66,935 remained, representing 37,216,592 km². All 83,019 southern ocean cells remained, representing 46,994,346 km². We divided each nominal 625 km² by polar stereographic areal scale at its center and rounded to the nearest square kilometre (EPSG 3411 and 3412). A second analysis used equal cells. Thresholding monthly concentration differs from averaging daily extents. Our constructed summaries do not reproduce official Sea Ice Index releases.

## Exact integer limits

Treat each square kilometre as one freely assignable unit, or each cell as one unit in the equal-cell analysis. Each unit in extent E has integer concentration between 15 and 100. Its contribution to ice area is concentration divided by 100. Let S be 100 times that area summed over E, and M count units below 80 within E. At fixed M the minimum S is 80E−65M and the maximum is 100E−21M. Hence

```
max(0, ceil((80E−S)/65)) ≤ M ≤ min(E, floor((100E−S)/21)).
```

Now suppose three extent counts at 15, a = 80−δ and b = 80+δ are released, with integer δ from 1 to 10. Use one bracket per analysis. Differencing these counts gives masses L, B, H in [15,a), [a,b), [b,100] respectively. Write x = M−L. Bracket counts alone imply 0 ≤ x ≤ B. For T the concentration sum within the bracket, and D the exterior sum, the feasible ranges are

```
80B−δx ≤ T ≤ (b−1)B−δx
Dmin = 15L+bH ≤ D ≤ (a−1)L+100H = Dmax.
```

To use global S, constrain T to [u,v] = [S−Dmax,S−Dmin]. To use local T directly, set u = v = T. For either release the sharp interval is

```
max(0, ceil((80B−v)/δ)) ≤ x ≤ min(B, floor(((b−1)B−u)/δ)).
```

For a witness, assign x units to [a,79] and B−x to [80,b−1]. Choose any integer in the intersection of the two T ranges. Initialize every unit at its class minimum. Spend the remaining concentration points one unit at a time, up to each unit’s maximum. Because every intermediate integer is permitted, the procedure always succeeds. Do the same for D if S is known. The same construction proves the aggregate formula. Without links across dates, subtraction of opposite endpoints yields sharp change extrema. Splitting square kilometres relaxes indivisibility of real grid cells, so ambiguity in this model can exceed ambiguity on a fixed geographic grid.

Global area is redundant exactly when both x = 0 and x = B survive, or

```
80B + Dmin ≤ S ≤ 79B + Dmax.
```

Exterior concentrations can then absorb the entire difference between extreme bracket splits. This need not hold in general. With only one unit in the bracket and nothing outside it, S determines the side of 80. For exact local T the interval width is at most floor((δ−1)B/δ), by subtraction before clipping and rounding. At δ = 1, T recovers x = 80B−T exactly. Adding S to known T checks only the exterior.

## Findings

An exhaustive reduced problem checked 19,448 sorted lists per width, including the empty list, across three widths and four release definitions. All 8,160 grouped feasible sets matched the formula including interior integers. Every observed M and change was within bounds. An [independent bisection calculation](review.md) agreed.

All eight primary changes admitted both signs from E and S alone. At the prespecified δ = 5, global S preserved both bracket endpoints in all 16 primary levels. Local T narrowed all 16. Both outcomes continued across every date and width in the panel. The table shows the number of changes with an interval strictly above or below zero. The global columns also apply to counts alone.

|Half-width δ|Primary global / 8|Primary local / 8|Controls global / 16|Controls local / 16|
|---:|---:|---:|---:|---:|
|1|7|8|12|16|
|2|6|7|10|12|
|3|3|5|7|10|
|4|1|4|5|7|
|5|1|1|3|5|
|6|1|1|3|3|
|7|1|1|2|3|
|8|1|1|1|3|
|9|1|1|1|1|
|10|1|1|1|1|

Across δ ≥ 2 the local summary added six primary decisions covering five distinct comparisons. The largest count gain occurred at δ = 4, shown descriptively after examining all widths. At δ ≥ 5 it added no primary signs. No weighted interval touched zero at an endpoint.

![Change intervals for all eight primary comparisons at half-width four](intervals.svg)

**Figure 1.** Global and local area constraints on the same three counts. Dots show changes calculated from all histogram bins. Question marks denote unresolved signs. Northern May, August and November gain signs with local T. The northern August lower limit of +517 km² is too close to zero to distinguish graphically. Its full-grid change is +289,282 km², with a global interval of [−105,591, +695,150] and local interval of [+517, +601,071] km².

Equal-cell weighting increased the primary local count at δ = 3 from five to six, and decreased the combined control local count at δ = 8 from three to two. A control local interval touched zero at δ = 9. In the [separate geometry audit](area-audit.md), subdividing projected edges changed 85 rounded weights without changing any of 744 distinct interval sign decisions. These checks concern numerical geometry. Even a small misclassification near a threshold can matter, especially for the August example.

## Reporting precision

A [follow-up](precision.md) tested equal-length codes. Four bits for the local numerator preserved only three of the six extra primary decisions at widths 2–4. Where the target count can be reported directly, four bits for it resolved 64 of 72 primary signs across widths 2–10, compared with 22 using even an exact local numerator.

## Interpretation and limits

The comparisons hold the number of summaries fixed. The local sum can require precision unavailable in a public bulletin. Cellwise retrieval errors, imputation, rounding of published statistics and spatial constraints on feasible histograms are outside the model. There is no random sample of months, independent replication across widths or statistical test of climate trends. Sign counts are properties of this panel. Global redundancy can reflect the large exterior mass relative to the bracket. The same result need not hold for a small region.

If the target is known at release time, publishing extent at 80% directly would settle the question by subtraction. The practical application here is auditing a restricted summary where the exact cutoff is missing. Before recommending any release change, test real rounded summaries on a wider panel and compare with simply adding the target threshold.

[Data attribution and replication](README.md) · [All change intervals](changes.csv) · [Search limits](sources.md). Possible venue after broader validation and assessment of demand for such summaries is *The Cryosphere* as a technical note. Current evidence supports a focused reproducibility example.
