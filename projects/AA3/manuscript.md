# Persistent Swiss ice that no one-to-one glacier match can retain

Methods and data note · 28 December 2026 · Suggested venue: Journal of Glaciology

## Abstract

Suppose a monitoring system tracks each glacier by at most one counterpart in a later inventory. How much mapped ice must then appear to disappear from its matched identity even though both maps show ice at that location? We compare three GLAMOS Swiss Glacier Inventories on a 20 m grid, allowing each cell to use any identity within 40 m along each coordinate in its own inventory. The least such disagreement is 23.8872 km² (2.547% of shared mapped area) in 1973→2010 and 13.9612 km² (1.558%) in 2010→2016. Restricting to fully surrounded interior points leaves 17.5796 and 8.1260 km². An independent implementation certified the optima. Treating each source record as a different identity more than doubles both rates. Published many-to-one parent links resolve much of the apparent discrepancy in the first comparison once numerical suffixes are aligned. These results quantify a cost of forcing unique spatial matches. Physical retreat and regional net area change require separate measurements.

## Why identity matters

A glacier can split as the ice changes, or its mapped fragments can receive new identifiers. Changing ice divides or survey practices can also move a boundary between two mapped glaciers without changing their combined footprint. [Linsbauer et al. (2021)](https://doi.org/10.3389/feart.2021.704189) already discuss these difficulties, account for parentage and caution against direct change estimates for 2010→2016. We ask what would be unavoidable for a system constrained to one-to-one matching, without assuming GLAMOS uses that convention.

Let O and N be old and new ice masks on a fixed grid, C their intersection. Each point has one old label on O and one new label on N. A partial matching chooses at most one partner per label on either side. Define gross spatial disappearance as the number of old points lacking their matched new identity at the same location. This equals |O minus N| plus the number of disagreements on C. Gross appearance similarly adds exactly those disagreements to |N minus O|. The difference of these two totals is unchanged. A disjoint part retained by a different descendant can therefore inflate both gross numbers. There is no corresponding identity inflation of net area change.

## A conservative comparison

Allow each point p in C to take any old label in Lₚ, the set present within Chebyshev radius r of p in O. Form Rₚ analogously on N. Thus r=40 m includes diagonal distances to 56.6 m. Keep both masks fixed and let assignments vary independently across points, without enforcing connectedness, area conservation per glacier or flow consistency. This deliberately favors agreement. Also test interior points where every center within the radius belongs to C. These points stay ice under bounded lattice displacements even if other points leave the masks. The interior loss count remains a lower bound on disagreement at those points under any such labeling. The interior rate has its own denominator.

For a matching M, a point can agree exactly when M intersects Lₚ×Rₚ. The forward direction follows from the allowed assignments. Conversely choose any available matched pair at each such point. Independence lets all choices coexist. The minimum disagreement is therefore |C| minus the optimal objective below. Group identical supports into patterns j of weight nⱼ. Write xₐᵦ for a selected link and yⱼ for a covered pattern.

    maximize   Σⱼ nⱼ yⱼ
    subject to Σᵦ xₐᵦ ≤ 1 for each a,   Σₐ xₐᵦ ≤ 1 for each b,
               0 ≤ yⱼ ≤ 1,    yⱼ ≤ Σ_{(a,b) in Lⱼ×Rⱼ} xₐᵦ,   xₐᵦ binary.

At radius zero this is standard [partition transfer distance](https://doi.org/10.1007/s11634-008-0029-0). At positive radii two disjoint selected links can both cover a single point. Summing edge counts overcredits such matches. Dropping each coverage cap gives a computable upper bound on retention and hence a lower bound on loss, clipped to zero. Pooling all members of an overlap component instead permits every point to agree by construction. See [related work](sources.md).

We checked each feasible integer solution against a scaled dual bound of the continuous relaxation. A [second implementation](review.md) retained every pattern explicitly, recomputed a primal solution and verified both systems of inequalities in integer arithmetic. The floored upper bounds equal the feasible integer objectives on these instances. This does not imply integrality on arbitrary maps.

## Evidence

[GLAMOS survey credits and CC BY 4.0 sources](credits.md) apply throughout. SGI1973 is based on 1973 imagery. SGI2010 ([Fischer et al. 2014](https://doi.org/10.1657/1938-4246-46.4.933)) covers 2008–11, SGI2016 covers 2013–18. Dates below denote releases by inventory name. Projection is CH1903+ / LV95 throughout, with area calculated on the projected lattice. The [protocol](protocol.md) fixed center inclusion, label grouping, radii, controls and thresholds. Synthetic tests preceded the 1973→2010 analysis. We [froze development](freeze.md) before using 2016 geometry. Both comparisons share 2010 and published aggregate comparisons were already known.

Group the 3,051, 1,999 and 1,400 polygon records by their trimmed SGI strings, yielding 2,732, 1,441 and 1,400 IDs. No blank IDs, invalid geometries or overlapping record assignments on the tested grids required intervention. Five 2010 records totaling 34.076 m² had no center on the base grid. Independent scanline counts agreed for all 6,450 records and every original ID pair. [Synthetic checks](synthetic.txt) agreed with exhaustive enumeration in 712 small cases. A shifted divide on a constant 200-cell footprint left 40, 20 or zero disagreements at radii zero, one or two cells. In another example two points supported all four possible links between two old and two new labels. A third supported just one link. Summing edge credits allowed a score of five on three points.

![Synthetic divide shift and comparison of minimum unmatched shares](figure.png)

**Figure 1.** Left, red indicates unavoidable disagreement under the optimal pairing in the constant-footprint example. Right, record and SGI ID use different label definitions. Interior is limited to fully surrounded points. The relaxed floor sums independent edge weights. Source for the right panel is GLAMOS, modified as described above.

## Results

Both 40 m predictions exceeded their registered thresholds of 0.5% and 0.2%. Values below count centers on the 20 m grid. Each center represents 0.0004 km². Loss always means disagreement on the specified common footprint.

| Quantity | 1973→2010 | 2010→2016 |
|---|---:|---:|
| Old only | 932,685 | 120,901 |
| New only | 16,351 | 163,071 |
| Common | 2,344,771 | 2,240,221 |
| Same literal ID required, loss | 63,916 | 74,484 |
| Optimal one-to-one loss at 0 m | 63,607 | 45,754 |
| At 20 m | 61,016 | 38,378 |
| At 40 m | 59,718 | 34,903 |
| 40 m interior only | 43,949 / 1,769,802 | 20,315 / 1,656,006 |
| 40 m treating records separately | 137,469 | 88,074 |
| 40 m relaxed loss floor | 33,632 | 15,034 |

On common ice the minimum rates at 40 m were 2.5469% and 1.5580%. On the 10 m grid they were 2.5481% and 1.5590%. A simultaneous 10 m shift along both axes on the original grid produced 2.5490% and 1.5600%. Sensitivity to identity definition is far larger. Using records separately raised the rates to 5.8628% and 3.9315%. At zero radius the positive-overlap components comprised 1,137 and 893 isolated pairs, 15 and 23 one-to-many groups, 8 and 8 many-to-one groups, and 79 and 84 many-to-many groups respectively. Component counts can depend on very small spatial intersections. See full [first](dev-results.csv) and [second](transfer-results.csv) results.

The later comparison actually has **more** newly mapped area than lost area. The discrepancy between its 120,901 old-only centers and an apparent gross disappearance of at least 155,804 centers illustrates why the extra counted loss should be reported separately. Methodological differences, especially improved identification of debris-covered ice, preclude interpreting the larger total mask as evidence of glacier advance.

### Parent identifiers and concentration

[Supplemental tests](attribution-plan.md) were specified after the first results, before inspecting individual contributions. In the 1973→2010 comparison, SGI2010's Parent1973 field agreed literally at just 1,121,530 common centers (47.8%). Stripping leading zeros from purely numeric suffixes after a hyphen, for example treating A10g-05 and A10g-5 as equivalent, produced no within-release ID collisions. Agreement rose to 2,329,207 (99.336%), above the proposed 90%. Eight centers lacked a parent value. The remaining 15,556 disagreements need not be coding errors. Several descendants may share one parent, which explains how this linkage can beat every one-to-one assignment. Normalizing the SGI IDs themselves left the two ordinary same-ID counts unchanged.

For an old label a, restrict to points with Lₚ={a}. Of these, at most the largest number sharing any single available new label can agree. Subtract that maximum from their count and sum over a for a lower bound. Reversing roles gives another. These bounds can overlap. We predicted that the stronger one would reach 80% of the exact minimum in each comparison. The old-side bounds were stronger in both cases, at 47,581 of 59,718 (79.68%) and 33,032 of 34,903 (94.64%). **The 80% prediction failed** in the first period. Reverse bounds were 12,359 and 3,881.

In development B56-07 had 131,249 old-side singleton centers. Even its best possible partner covered only 103,309. The remaining 27,940 account for 58.7% of the old-side bound. Removing its singleton centers still certifies at least 19,641 disagreements. Removing the top five leaves 6,204. In transfer A14g-02 contributed 5,285 of 33,032 (16.0%), leaving 27,747. Omitting the five largest leaves 17,619. Across disjoint 40 m support components the largest losses were 38,301 and 5,292. Remaining components contributed 21,417 and 29,611. [Development](dev-contributors.csv) and [transfer](transfer-contributors.csv) tables list alternatives and counts.

## Interpretation

These are conditional properties of published geometries, with no random-sample uncertainty claimed. The radius is a stress parameter. There is no evidence it describes the true location errors. The model does not account for larger displacements, disappearance of ice between acquisitions, seasonal snow, uncertain outlines beyond the neighborhood, or different inclusion rules. Shared map coverage does not prove continuous ice presence or stable parcel identity over time. The two comparisons differ in duration, mapping and conventions. Their rates cannot establish a trend.

The practical check is to retain the common-mask count, flag unmatched persistent ice separately, and examine lineage links before treating tracked losses as changes in extent. The paired maps alone cannot attribute the residual to faulty mapping, real glacier fragmentation or changing drainage. Testing those explanations would require independent image interpretation or physical divide histories.
