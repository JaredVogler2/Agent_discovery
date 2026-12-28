# G1a independent review • 2026-12-28 UTC

I used only protocol.md, selection.csv, date_counts.csv and masked.csv before assessment. Run `python3 -B independent_review.py` from this directory. I generated admissible intervals directly, represented contributions as integer date and exposure pairs, and used bisection with exact rational residual checks. An endpoint is attained when the extremal sum of (date minus candidate times exposure) is zero at a realized ratio with positive denominator. The separable optimum multiplies each identical row class by its multiplicity. At least one strictly positive contribution is guaranteed in every sampled box in this panel. I checked midpoint first and last positive histograms, exact daily recovery, coverage, interval validity and nesting. This is a separate AI review in the same model family. It does not verify upstream cleaning or reproduce the separate small-calendar computational controls.

Twelve years qualify, with ten consecutive-year pairs. Each design below has 20 defined schedule assignments and no ties. Every contiguous shift interval is strictly narrower than the independent-day relaxation.

|Schedule|Midpoint reversals|Both magnitudes >1 day|Robust across source ranges|Sign identified from visit-only constraints|
|---|---:|---:|---:|---:|
|Primary, opposite masks|1|0|1|2|
|Primary, same masks|0|0|0|1|
|Weekly-like, opposite masks|1|0|0|15|
|Weekly-like, same masks|0|0|0|15|

The decisive case is 2005 late to 2006 early. The reconstructed calendar centroid shifts +0.5294 days, with admissible bounds [+0.5026,+1.0456]. The weighted sampled shift is −5.3636 days with bounds [−5.4088,−5.1496]. Strict disjoint signs verify the reversal even if each admissible date is selected adversarially. Visit-only interval constraints for those same sampled observations still allow shifts from −30.6348 to +28.8034 days. The weekly-like comparison reverses in the same direction at −0.0347 days but loses sign robustness.

This verifies a counterexample under the given masks. The smaller underlying shift is under one day, the two reversals concern the same calendar years, and the chosen synthetic visits do not establish how actual field surveys were biased. Known rosters, single contiguous activity, complete detection and independent endpoint choice are important model assumptions. Selection summaries alone cannot establish representativeness.
