# Independent checks

The lead reconstructed feasibility from the protocol before receiving the investigator’s Iowa results. Both use the same extracted data and solver family. In [cumulative.py](cumulative.py) each delay bin q has a nondecreasing cumulative planting mass z(i,q) ending at m(q). Summing over q gives planting. Define C(t) as the sum over q of z(t−q,q). Emergence through week t lies between C(t−1) and C(t). Every value in each envelope is jointly attainable because splitting the cohort first eligible in week t between t and t+1 affects only reading t. The ten [Iowa checks](Iowa-lead.txt) agree with the direct formulation. Final columns indicate A at 0.5 and B− at 2 percentage points.

## A hand check using 2019 alone

Let a and b be percentages emerged on May 12 and June 16. Within each positive-mass delay bin, B− and planting reports give the following bounds at tolerance 2. For a use planting through May 12 minus q+1 weeks, for b use planting through June 16 minus q weeks. Use zero as a lower bound if missing.

|q|a at least|b at most|17b − 13a at most|
|---|---|---|---|
|0|34|100|1258|
|1|19|95|1368|
|2|2|82|1368|
|3|0|78|1326|
|4|0|72|1224|
|5|0|50|850|

Averaging with bin weights preserves the upper bound 1368. The [reported emergence](Iowa.csv) requires a ≤ 7 and b ≥ 86, hence 17b − 13a ≥ 1371. Increasing tolerance by δ raises the upper bound and lowers the lower bound by at most 30δ each. Thus tolerance must reach at least 2.05 percentage points. This bound need not be tight. The contradiction explains every Iowa pair rejection at 2 points without invoking a difference between years. It depends on common area weighting and the model assumptions in the [protocol](protocol.md).

## Illinois transfer and two hand proofs

The [independent classifications](Illinois-lead.txt) from the locked panel agree on every single season and pair. Unlike Iowa, both pair conflicts survive the single-season control. The following certificates were found after testing by searching for weighted sums of inequalities, then simplifying coefficients. Each row contains six numbers whose weighted average over the shared distribution must be nonpositive. Use [Illinois reports](Illinois.csv) and tolerance 2 points.

|Row|Reading|0|1|2|3|4|5|
|---|---|---|---|---|---|---|---|
|A|30 April 2023, 4|10|2|−6|−6|−6|−6|
|B|19 May 2024, 49|−22|3|13|20|34|42|
|C|26 May 2024, 65|−19|−6|19|29|36|50|
|D|18 May 2025, 54|−24|−4|18|34|43|49|
|5A+B+C|2023 with 2024|9|7|2|19|40|62|
|8A+3D|2023 with 2025|8|4|6|54|81|99|

Here A–D denote rows only. A takes the minimum fraction already planted q+1 weeks earlier, subtracting 6, the most that could have emerged in aggregate. For example, the 23 April planting report of 18 gives 18−2−6 = 10. For B–D subtract the maximum fraction planted q weeks earlier from the minimum aggregate emergence. Thus B starts with 49−2−(67+2) = −22. Missing planting readings use trivial bounds. The same weights must average each relevant row to at most zero. Both sums are positive in every column, which is impossible for any such weights. The [integer check](bounds.py) recomputes the table.

These statements concern compatibility at the specified reporting tolerances. The extra 5% multiplicative stress test removes the rejections by B−, so percentage weighting matters.

## Constructive daily validation

Using the fitted planting curves and weights in [the exact checks](verified.txt), the lead constructed 4,800 equal units in each of 2022 and 2023. In every week with planting, each percentage point supplies one unit delayed four days, 34 delayed eleven days and 13 delayed eighteen days. For each emergence week the [construction](bounds.py) assigns Monday planting to just enough newly eligible units to meet the lower emergence bound and Sunday to the rest. It then recounts every published margin directly from daily dates. Both seasons fit at two points. This is a feasibility example, with freedom to associate the weekday and the lag within each week. It cannot identify the actual delays.
