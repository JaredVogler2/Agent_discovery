# What survives a wind speed cutoff? Conditional angular bounds and a two-year masking experiment

*Methods draft for review. Potential outlets include Journal of Applied Meteorology and Climatology and Atmospheric Measurement Techniques. No authorship or submission decision.*

## Abstract

Reporting the frequency of low winds separately can change which sector appears most often. Does preserving the original sector then tell us where the speed-weighted resultant points? We derive a sharp projection bound conditional on that sector. It pairs ranked speeds with feasible sector scores and uses discrete concavity to search the winner's frequency. We artificially censored positive reported winds up to 3 m/s on selected days at twelve US airports. In 2023 the prevailing sector changed on 505 of 3,350 days, but the weighted bearing turned more than 45° on just 64. A count and speed cap alone permitted such turns on 853 days. Adding the original sector excluded 30 of them, below the registered 5% threshold. The corresponding 2024 fraction was 41/820, exactly 5%. In the registered transfer comparison, three bits describing the magnitude of the suppressed resultant excluded 514 of 820 possibilities, close in count to an eight-sector histogram's 520. The sets of days differed. These are deterministic results for artificial deletion of valid reported winds. They do not recover bearings for actual calm observations.

## Motivation

[Truppi (1968)](https://openalex.org/W2055976694) connected reported calm frequencies at airport stations to differences in anemometer starting speeds. [Applequist (2012)](https://doi.org/10.1175/JAMC-D-11-0193.1) studied directional bias in constructing wind roses. The [python-windrose implementation](https://github.com/python-windrose/windrose) offers a threshold separating low values from the plotted distribution. A user comparing products with different cutoffs may see the most frequent bearing change. The direction of the vector sum, which weights strong winds more heavily, can behave differently.

We ask a conditional question. Given the retained reports, number of omitted positive speeds, speed cap and original winning sector, can any completion change the resultant by more than 45°? Requiring the same completion to satisfy the frequency and projection conditions matters. A secondary question compares summaries that could be preserved during thresholding. These combinations of released fields are hypothetical.

## Geometry and algorithm

Let R be the sum of retained speed-weighted unit vectors, using wind-from bearings. Let H be the omitted sum. The unsigned angle between R and R+H exceeds 45° exactly when the completed vector projects positively on either outward normal to the closed 45° cone about R. R contributes −|R|/√2 along each normal. With n omitted speeds bounded by c, the unconstrained maximum additional projection is n c.

For a known most frequent sector m, let a_j be the retained sector counts and q the full count in m. Number the sectors from zero and favor smaller indices in a tie. We must add q−a_m observations to m. Sector j≠m can take at most q−a_j−1 if j<m and q−a_j otherwise. Feasible q are consecutive. The best score in a sector is the cosine of the angular distance from the normal to its closure. Floor negative scores at zero if omitted speeds may approach zero. Take the required copies of the winner's score and fill remaining positions with the best available scores from rival sectors. Pair the largest speeds with the largest scores, using the cap for each unknown speed.

The [proof](proof.md) shows that the optimal projected value is discrete concave in q. For each prefix of the sorted sectors, the number of selected slots is the minimum of two affine functions of q. The sum of the largest weights over that many slots preserves concavity. Summing with nonnegative adjacent score differences proves the claim. After sorting weights the sector computation takes O(K log K + K log(n+1)) time per normal for K sectors. This is a specialization of familiar ordering and assignment arguments. The nontrivial constraint is the prescribed plurality winner. A positive supremum witnesses possible strict escape even at half-open sector boundaries. We set numerical margins within 10⁻⁷ tenths of m/s aside.

## Observations and design

We used [NOAA Global Hourly](https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database) for the twelve airports in the [primary registration](protocol.md). We selected the latest qualifying routine FM-15 report per UTC clock hour with normal wind type, valid positive speed and direction and both quality codes 1 or 5. We obtained 93,041 hourly reports for 2023 and 93,801 for 2024. Calm, variable and missing directions were already outside this population. We required at least 16 usable reports per UTC day, at least one masked report and at least six retained reports. All eligible full and retained resultants were nondegenerate.

The primary analysis used eight sectors centered at multiples of 45° from north. It predicted mode changes on at least 10% of eligible days and at least 5% newly excluded turns among 100 or more days permitting a turn under the cap alone. Days with ties were included with deterministic resolution, then dropped in sensitivity analysis. Additional comparisons used known hidden speeds, full suppressed sector counts, alternate sector counts and cutoffs. These are descriptive criteria. No random sampling, population confidence limits or independent site assumption is used.

A [registered follow-up](followup.md) on the inspected 2023 panel compared the full prevailing sector with the suppressed subset's own mode and an eight-bin signed transverse component. We also computed four-sector histograms at four fixed rotations. The [2024 transfer](transfer.md) used the same airports and added the geographic octant of H, its signed component along R and its magnitude. Components are normalized by n c and binned uniformly over [−1,1], magnitude over [0,1]. Thus each scalar takes three bits, like a single octant. The octant release sends north when |H|<10⁻⁸ tenths of m/s and allows this negligible disk in every bin. This occurred twice. Bounds use the entire sector or bin, taking the largest permitted projection. For instance a magnitude bin with upper edge b limits the extra projection to b n c. The amount of information in a full histogram varies with n.

## Results

| Site-day outcome | 2023 | 2024 |
|---|---:|---:|
| Eligible | 3,350 | 3,319 |
| Most frequent sector changed | 505 (15.1%) | 478 (14.4%) |
| Sector centers separated by at least 90° | 227 | 217 |
| Actual resultant turn beyond 45° | 64 | 47 |
| Both a mode change and a turn beyond 45° | 29 | 31 |
| Turn possible given count and cap | 853 | 820 |
| Newly excluded by original prevailing sector | 30 (3.52%) | 41 (5.00%) |

The first prediction held both years. Dropping all days with ties in either sample reduced the frequencies to 268/2,886 (9.3%) and 253/2,874 (8.8%). Thus even the headline frequency depends on how ties are treated. The second prediction failed in 2023 and met its cutoff exactly in 2024. Leaving out one airport at a time gave 2.85–3.95% and 4.50–5.64%. With individual hidden speeds known the sector excluded 34/563 and 37/554 remaining possibilities. All six primary projection variants had zero unresolved numerical boundaries and zero contradicted exclusions across the registered configurations.

Changing the cutoff changes which days qualify. In 2023 mode changes occurred on 197/2,359 days at 2 m/s and 580/3,035 at 4 m/s. In 2024 the corresponding fractions were 186/2,278 and 562/3,077. At 3 m/s switching from eight to sixteen sectors raised change counts to 699 and 655. Using nine 40° bins to better fit 10° reports yielded 571 and 538. [Detailed summaries](summary.csv) and [transfer summaries](2024/summary.csv) include tie exclusions, overlaps, every airport and omission ranges.

### Which summary helps?

The entries below are counts of previously possible turns ruled out. The 2023 alternatives beyond the original winner and eight-sector counts were follow-up analyses. The last three summaries were registered for 2024 only.

| Available summary | 2023 of 853 | 2024 of 820 |
|---|---:|---:|
| All-report mode | 30 | 41 |
| Slow-only mode | 175 | 176 |
| Signed transverse component | 85 | 94 |
| Four-sector counts at 0°, 22.5°, 45°, 67.5° | 407, 407, 409, 420 | 385, 399, 388, 379 |
| Eight-sector counts | 536 | 520 |
| Geographic octant of H | — | 493 |
| Signed axial component | — | 368 |
| Magnitude of H | — | 514 |

The 2023 prediction that the slow-only mode at least doubled the exclusions held, as did the minimum of 200 for every coarse histogram. The expectation that the signed transverse component would outperform the slow-only mode failed. A small transverse component still permits the hidden sum to point almost directly against R. In 2024 all three transfer rankings held. The slow-only mode more than doubled the full mode's exclusions and exceeded the transverse count. Octant beat slow-only mode. Magnitude narrowly exceeded octant.

![Three-bit versus histogram exclusions and the site-level split between octant and magnitude](certification.png)

*Figure 1. Denominators are count-only possibilities overall and at each airport. No site is selected for a particular ordering. Each summary is evaluated separately.*

The aggregate difference of 21 between magnitude and octant hides substantial disagreement. They excluded 318 cases jointly, 196 only by magnitude and 175 only by octant. At Los Angeles magnitude excluded 61 of 78 cases against 19 by octant. At Seattle the corresponding counts were 46 and 76 of 91. The eight-sector histogram and magnitude excluded 375 cases in common, despite similar marginal totals. A scalar magnitude reveals cancellation that coarse directional counts alone can miss. An octant can instead rule out adverse orientations even when the vector is large.

## Verification and limits

[Enumeration](exhaustive.txt) checked 511,758 small instances including impossible winners, 1,142,802 fixed-count optima and 308,043 second differences. No counterexample surfaced. On the panel, binary search was checked against every feasible q. The [independent checker](review.md) used bounded dynamic programming over sectors for the primary comparison. Both implementations share the filtered input. No proposed exclusion contradicted the held-back vectors.

These results concern masking measured low-speed values. They cannot establish what a sensor would have recorded below its own starting speed. Changing station coverage or local weather could change all frequencies. Airport siting, UTC day boundaries, measurement quantization, the index tie rule and serial correlation limit interpretation. Independent arbitrary omitted directions and speeds can be physically pessimistic. The same airports in two years provide temporal transfer only. The 2024 magnitude and octant comparison needs replication at new sites. A single bit about an already chosen threshold could convey the realized yes/no answer directly. The reusable summaries here support later bounds, without an optimal compression claim. No hardware or deployment performance has been tested.

[Sources and literature comparison](sources.md) · [Proof](proof.md) · [Reproduction](README.md)
