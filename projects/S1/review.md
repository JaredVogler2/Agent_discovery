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
