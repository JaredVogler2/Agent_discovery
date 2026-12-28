# Minimum vertical drift of a monotone river rating under uncertain paired measurements

Technical note draft for hydrological and mathematical review. A possible venue is *Hydrology and Earth System Sciences*. No authorship assigned.

## Abstract

When stage falls as measured discharge increases, how rapidly must a monotone inverse rating change to accommodate both visits? The answer depends on whether the entire rating must move together. We derive exact minima for free deformation, a common vertical shift, and mixtures, allowing each measured discharge and stage to lie in a closed interval. Forced discharge orders suffice even though the actual discharges are unknown. A synthetic family separates the minima by an unbounded factor and can require arbitrarily long cycles of comparisons. Of 24 large-river station seasons in 2011 and 2019, 19 passed a prespecified sampled-crest test. Allowing ±5% discharge and ±0.02 ft stage, two required more than 0.01 ft/day of vertical drift. All 19 admitted a common shift at the free minimum, contrary to a second prediction. One preceding-year comparison separated the models. At Vicksburg in 2011 a change of less than 0.1 percentage point in discharge tolerance removed the largest rate requirement. These bounds test consistency under stated tolerances and carry no direct attribution to bed movement or other hydraulic mechanisms.

## Motivation

A rating converts measured river stage to discharge. Discrete measurements provide calibration information distinct from a discharge time series produced by the rating itself [1]. Flood hysteresis, changing hydraulic controls and seasonal vegetation complicate this relationship [2–5]. Estimating a changing curve can require prior knowledge of when and how it changes. We ask a weaker question. How small could the maximum rate of vertical change have been, even granting unrestricted monotone curve shapes and favorable choices within the measurement intervals?

A common vertical translation is an idealization. It gives the same stage offset at every discharge. A different model allows the offset to depend on discharge. A single inverted pair constrains either model, but a set of pairs can force conflicting demands on the same translation. We examine this distinction using a deterministic comparison established before analysis in the [protocol](protocol.md).

## Methods

### Exact feasibility

At visit i, time tᵢ is known and distinct. Discharge qᵢ lies in [aᵢ,bᵢ] and stage in [Lᵢ,Uᵢ]. Model stage as H(t,q)=G(t,q)+z(t). For every time, G is nondecreasing in q. For every discharge, G is r-Lipschitz in time. The common shift z is s-Lipschitz. Call the smallest r at s=0 the free minimum F, and the smallest s at r=0 the common minimum C. At the smallest attainable total rate r+s=F, let R denote the smallest feasible r.

Write dᵢⱼ=|tᵢ−tⱼ|. A forced comparison i≼j means bᵢ≤aⱼ for distinct i,j. Feasibility is equivalent to finding shifts zᵢ with

    zᵢ − zⱼ ≥ Lᵢ − Uⱼ − r dᵢⱼ     for i≼j
    |zᵢ − zⱼ| ≤ s dᵢⱼ             for consecutive visits.

Necessity follows from monotonicity and the two rate bounds. For sufficiency, after subtracting z from the stage intervals, any adjusted lower stage exceeding another adjusted upper stage by more than r times the time difference forces a strict order on the unknown discharges. Such requirements are transitive by the triangle inequality. Each requirement admits strict separation by the first displayed constraint. The resulting finite order permits simultaneous choices within every interval, using sufficiently small increments along chains. The maximum of the adjusted lower stages minus r times elapsed time over chosen discharges below or equal to q, with a low constant floor, fits all visits. The [proof](proof.md) gives explicit increments, continuous interpolation and the case of touching endpoints.

Consequently F is the largest positive (Lᵢ−Uⱼ)/dᵢⱼ among forced comparisons, or zero. For C, form directed edges j→i for these comparisons and both directions between time neighbors. On each cycle sum the stage differences Lᵢ−Uⱼ as B and their elapsed times as A. Sum the elapsed times on neighbor edges alone as D. Each cycle requires B≤rA+sD. Conversely, when every cycle satisfies this bound the resulting difference constraints admit a potential. Standard cycle-ratio ideas [6] then yield

    C = max({0} ∪ {B/D for D>0})
    R = max({0} ∪ {(B−FD)/(A−D) for A>D}).

The [solver](solver.py) repeatedly raises an exact rational candidate to the bound of a violating cycle and stops with a feasible potential. It also constructs discharge and stage choices. We make no claim of optimal computational complexity. Isotonic fitting under Lipschitz constraints has an established literature [7]. Here discharge order is partly unobserved, with rate constraints in the separate time coordinate.

### Tests and data

We enumerated every three-visit case at days 0, 1 and 3 with discharge and stage independently taking any closed interval whose endpoints belong to {0,1,2}. We compared the free result against latent-order enumeration and the cycle calculations against simple-cycle enumeration. Additional tests used stationary and translating return pulses, and a family of k reversed pairs with 2≤k≤10, spacing M∈{4,10,100} days.

We downloaded USGS field and channel records [8] for the 12 fixed stations in the [protocol](protocol.md), 2000–2024. Each accepted visit required one approved unqualified discharge and mean gage height at the same visit and time. Direct acoustic Doppler current profiler or point-velocity channel measurements had to support the discharge within 1%. A unique channel for the visit could be used directly. Otherwise we required a single unambiguous measurement number and method at the field timestamp. A channel agreement check concerns provenance and does not provide independent calibration of error. Reported datum was “None” throughout the retained stages, so datum stability could not be verified.

Each March–August UTC window required at least four visits and an observed interior discharge at least 10% higher than both endpoint discharges. A closer loop required overlapping discharge intervals on opposite sides of the earliest sampled maximum. Windows can span multiple events. We chose 2011 and 2019 as the primary flood seasons [9–11], 2010 and 2018 as comparisons and all other years descriptively. We predicted at least one primary F>0.01 ft/day and at least one primary C>F for ±5% discharge and ±0.02 ft stage. The first threshold corresponds to 0.30 ft over 30 days at constant rate. All tolerances are sensitivity scenarios without probability coverage guarantees.

## Results

### A separation that cannot be seen in triples

The 46,656 three-visit cases agreed with enumeration. Of these, 12,438 had positive F and none had C>F. In a triangle two adjacent order edges collapse to one by transitivity without losing stage gain. A remaining single comparison cannot exceed the free bound on its return path in time. Both pulses recovered their generating rates, zero and one.

For i=0,…,k−1, take discharges 2i+1 and 2i+2 with stages 10ki+1 and 10ki at times iM and ((i+1) mod k)M+1 respectively. Our original F=1/(M−1) forecast **failed in 24 of 27 cases**. The forward comparisons span M+1 days and the wraparound comparison spans T=(k−1)M−1 days. Thus F=1/min(M+1,T). Summing all k forced inversions and regrouping by time block requires C≥1. Assigning unit shift to the first visit and zero to the second in each time block attains C=1. The only tight cycle uses all k comparisons. Hence C/F can grow without bound, and no fixed maximum cycle size suffices. A [subsequent derivation](family-review.md) gives R=k(1−F)/(2T) with explicit witnesses. The corrected formulas hold for every k≥2 and M≥4.

### Measurements

The 16,676 field and 7,652 channel rows yielded 7,566 relevant station-visit-time groups. We excluded seven ambiguous pairs, 21 unapproved pairs, 174 for method and 38 for channel flow. Of 7,326 accepted pairs, 6,410 used acoustic Doppler and 916 used point velocity. Among 24 primary windows, one lacked four observations and four lacked a sampled crest. The largest eligible scenario window across all years contained 68 visits. The solver needed at most seven potential checks for C and six for R.

| Primary scenario | Eligible | Closer loop | F>0 | F>0.01 | C>F | Largest F in ft/day |
|---|---:|---:|---:|---:|---:|---:|
| ±5%, ±0.02 ft | 19 | 17 | 5 | 2 | 0 | 0.14037 |
| Reported values exact | 19 | 4 | 17 | 16 | 4 | 0.84265 |
| ±10%, ±0.05 ft | 19 | 18 | 1 | 1 | 0 | 0.04871 |
| Good or Excellent only, main boxes | 8 | 7 | 3 | 2 | 0 | 0.06048 |

The first field prediction held. The second failed. Even the 17 closer loops did not force a separation in the main scenario. Exact recorded values produced a maximum C−F of 0.02669 ft/day at Kansas City in 2019. Exactness is a strong assumption for rounded measurements.

At **Vicksburg, 2011**, June 21 at 15:51 UTC gave 903,000 ft³/s and 39.13 ft. July 5 at 18:23 gave 1,000,000 ft³/s and 37.11 ft. The remaining vertical gap of 1.98 ft over 14.106 days required 0.14037 ft/day. The first discharge rating was Good and the second Unspecified. All 44 single deletions retained eligibility. Omitting June 21 reduced F to 0.00757, omitting July 5 gave 0.02919, and every other deletion retained the maximum. For largest primary C−F, all 19 windows tied. The prespecified first station and year, Metropolis 2011, retained zero F and C through all eight deletions.

At **Rulo, 2011**, June 21 at 18:12 UTC gave 176,000 ft³/s and 26.21 ft. July 13 at 17:39:30 gave 214,000 ft³/s and 24.75 ft. These implied 0.06461 ft/day. The latter rating was Poor. Limiting both sites to Good or Excellent readings still gave 0.06048 at Rulo and 0.02919 at Vicksburg via other comparisons. Rulo alone exceeded 0.01 in the wider scenario.

### A preceding-year comparison

Three of 16 preceding-year windows and eight of 169 other windows exceeded 0.01 in the main scenario. Only **Omaha 2010** among all 204 eligible windows separated the minima. This comparison cannot count toward the primary prediction.

| UTC date | Discharge (ft³/s) | Stage (ft) |
|---|---:|---:|
| March 12 | 39,900 | 18.96 |
| March 22 | 98,200 | 27.16 |
| May 13 | 44,700 | 19.04 |
| June 21 | 81,400 | 27.95 |

All four discharges were rated Good. Write z₁ to z₄ in table order. The forced orders require z₁−z₃≥−0.12 and z₄−z₂≥0.75 ft for a common shift. Their sum also equals (z₁−z₂)+(z₄−z₃), bounded by C times about 48.7 days. This yields 0.01294 ft/day, attained on the full 34-visit window. The strongest pair alone requires 0.00824 ft/day. At that smaller total rate, a free component of at least 0.00219 ft/day is needed.

### Exploratory tolerance sweep

![Required rates by flow tolerance, including the sharp Vicksburg step and the persistent Omaha gap](figure.svg)

**Figure 1.** Selected cases from the [follow-up](tolerance.md), fixed ±0.02 ft stage. The displayed range zooms in on ±3% to ±10% discharge. Dots identify the value at a downward step. Panel B uses a smaller vertical scale. A common shift and free deformation require identical rates where the two traces overlap.

For positive discharges x≤y, the order is forced through e=(y−x)/(x+y) inclusive at relative half-width e. The [sweep](sweep.csv) covered 2,910 endpoints and open regions from 0 through 10% for the 19 primary windows and selected Omaha control. Both F and C were nonincreasing. Vicksburg fell from 0.14037 to 0.00757 immediately after 97/1903 (5.097%). Rulo stayed above 0.01 even at 10%. Both predictions held.

The Omaha gap persisted after the forecast cutoff 8/141. C fell to 0.01231 while F stayed at 0.00824. A replacement cycle maintained separation, which ended only after 29/428 (6.776%). A single critical cycle cannot establish the full tolerance range. Four primary windows showed separation at some tolerance. The [bands](bands.csv) were [0,5/357] at Rulo 2011, {0} at Kansas City 2019, (9/1595,3/514] at St. Louis 2019 and (0,1/283] at Baton Rouge 2011. Thus even though widening tolerances relaxes both rate requirements, it can create a gap between them.

## Interpretation and limitations

The estimates are lower bounds on what is consistent with the observations and specified model. F=0 allows a stationary monotone rating, even if that rating has implausibly steep sections. A positive bound can reflect hysteresis, backwater, datum discontinuities, bed change, nonconcurrent measurements or error outside the intervals. The inverse rating can be physically inadequate. No bed movement, persistence, causal process or validity of an operational rating is established. Time variation within a visit was ignored. Independent choices inside boxes permit coordinated errors and disregard rounding structure or discharge-dependent covariance.

The sampled stations, dates and observed crests select well-measured rivers and events. Windows share stations and weather, and maxima select extreme pairs. There are no population frequencies, significance tests or multiple-comparison-adjusted discoveries here. The preceding-year contrast and detailed tolerance curves warrant replication on other rivers with verified datum histories, uncertainty estimates and constraints on hydraulic slope. Their main immediate use is to identify specific visits where interpretation is fragile.

## Availability and references

[Reproduction guide](README.md), [independent field review](field-review.md), [method proof](proof.md) and [search record](sources.md). Data credited to USGS.

1. Turnipseed and Sauer. [Discharge measurements at gaging stations](https://doi.org/10.3133/tm3A8).
2. Tomkins. [Uncertainty in streamflow rating curves](https://doi.org/10.1002/hyp.9567).
3. Vatanchi et al. [Hysteresis-influenced stage-discharge rating curve](https://doi.org/10.1007/s00477-024-02716-0).
4. Mansanarez et al. [Shift Happens!](https://doi.org/10.1029/2018WR023389).
5. Perret et al. [Cyclic stage-discharge shifts](https://doi.org/10.1029/2020WR027745).
6. [Improved Algorithms for Computing the Cycle of Minimum Cost-to-Time Ratio in Directed Graphs](https://arxiv.org/abs/1704.08122).
7. [Lipschitz Unimodal and Isotonic Regression on Paths and Trees](https://arxiv.org/abs/0912.5182).
8. USGS. [Field measurements](https://api.waterdata.usgs.gov/ogcapi/v0/collections/field-measurements?f=json) and [channel measurements](https://api.waterdata.usgs.gov/ogcapi/v0/collections/channel-measurements?f=json). Retrieved 2026-12-28.
9. Jones. [Bed-load and water surface measurements during the 2011 Mississippi River flood at Vicksburg](https://doi.org/10.21079/11681/27112).
10. Schenk et al. [Geomorphic change on the Missouri River during the flood of 2011](https://doi.org/10.3133/pp1798i).
11. Pal et al. [The 2019 Mississippi and Missouri River flooding](https://doi.org/10.1029/2019GL086933).
