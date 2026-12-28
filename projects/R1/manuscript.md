# Unknown inspection days can erase a cross-era difference in bridge deck ratings

*Negative study and follow-up methods note for review*

## Abstract

The registered comparison of Ohio and Pennsylvania failed. A stability filter left only 19 early Ohio records, and Pennsylvania had a larger minimum difference between eras than predicted. We asked whether two samples of decks initially rated 5 could share a distribution of time to first subsequent poor rating given interval observations. With Pennsylvania inspection months treated as synchronized dates, at least 3.908% of probability mass had to differ between the two distributions. Keeping alternate annual releases reduced this to 3.482%. A different sensitivity, allowing even slight within-month timing variation, reduced it to 0.176%. In a follow-up model, equality became feasible exactly when the combined allowable displacement of baseline and follow-up dates exceeded half a month, for displacement below one month. In Ohio, a mass change in reported protective-system codes made the comparison depend strongly on a proposed maintenance filter. Neither finding measures a causal effect of inspection scheduling or maintenance.

## Motivation

A deck rated 5 (fair) at a routine inspection and 4 (poor) two years later may have crossed that threshold at any intervening time. A later annual inventory may repeat the same visit. A survival model can interpolate risk, but how much of an apparent difference must survive every interpolation? Work on [deck censoring](https://doi.org/10.1061/jbenf2.beeng-7930), [irregular intervals](https://doi.org/10.1201/b10430-160), [semi-Markov deterioration](https://doi.org/10.1061/%28asce%29is.1943-555x.0000298) and [latent improvement](https://doi.org/10.5281/zenodo.25522404) motivates a finite compatibility check before fitting a deterioration law. Our focus is how much the check changes when hiding visits versus acknowledging that visit days are unreported.

## Data and design

The [protocol](protocol.md) fixed disjoint seven-release cohorts for Ohio and a locked Pennsylvania comparison, 2012–18 and 2019–25. [FHWA National Bridge Inventory](https://www.fhwa.dot.gov/bridge/nbi/ascii.cfm) highway records give annual snapshots. We linked exact structure numbers within state and era, selected baseline deck code 5 and used item 90, the last routine inspection month. We required unique complete records, valid nondecreasing dates, agreement at repeated dates and at least two distinct dates. We held construction year, main material, length, reconstruction year and deck type and surface codes fixed, excluded reconstruction years at or after the initial inspection year and removed increases in deck rating. See [screen counts](screen.csv) and [coding details](sources.md). An era begins at its baseline record's inspection, potentially before its first release. Bridges may recur across eras.

This conditions on survival and future records. A change in a protection code may reflect maintenance, reclassification or correction. Constant codes cannot exclude repairs. Some routine interventions need never change item 106. Inspection scheduling can depend on condition. We assume the deck rating describes status at each recorded visit and no unobserved poor spell ended before first detection. Violations include special inspections, rating revisions, repair and inspector disagreement. The target is remaining time from a selected fair visit to the first subsequent poor status under hypothetical monitoring. Initial time already spent in fair condition is unknown.

## A finite compatibility test

For each record let L denote the elapsed month of the last nonpoor inspection before first poor (rating ≤4), and U the first poor inspection month. With no poor visit use the last available inspection for L and infinity for U. Allow months L+1 through U, capping both endpoints at 61 to pool all times beyond 60. Give each record equal mass within era, except in the composition sensitivity. Each record's mass can split arbitrarily across allowed months. This represents uncertainty conditional on observed history, without selecting a single deterministic date per bridge.

Let D be the smallest total variation distance between compatible early and late distributions. It equals one minus the maximum mass matchable between intersecting intervals. Every shared mass at a month induces a pairing of its contributing records. Conversely, put each matched portion on a common allowed month and place any unmatched portions arbitrarily within their intervals. Thus D is sharp. If each era may relocate an arbitrary fraction of its probability mass without timing constraints, D/2 per era suffices by moving both distributions to their midpoint, and less cannot suffice by the triangle inequality. This measures robustness to mass reassignment, not the number of faulty records.

For a set A of months write E(A) and F(A) for the total early and late weights of intervals **wholly contained** in A. Then

    D = max_A [ E(A) + F(complement A) − 1 ].

Every such pair of subcollections is disjoint across eras. For equality, form the flow network from a source to early records with their weights, across intersecting pairs at capacity greater than one, then from late records to sink with their weights. A minimum cut has no crossing intersection edge. Let A be the union of early intervals on the source side. All sink-side late intervals lie in its complement. Their combined mass with the source-side early intervals equals two minus cut capacity, proving equality by maximum flow/minimum cut.

The [program](analyze.py) colors months early or late. A contained interval belongs to one monochrome run, so a run scores the corresponding contained mass. For each endpoint and final color maximize over all possible final run starts, adding the best opposite-color score before that start. This takes quadratic time in the number of months after tabulating contained masses. We checked 441 pairs of two-record panels on three months by enumerating assignments. Equal record masses there permit deterministic matches by integral flow. A [separate check](review.md) used earliest-expiry matching on the primary and thinned records. In this panel the best one-sided CDF separation over all cut months already attained D for all registered variants. The general calculation permits disconnected witnesses.

## Registered results

|State and baseline release|Retained / initially fair|Median visit gap, months|Repeated dates among adjacent releases|First poor by release offset 5|Compatible risk by month 60|
|---|---:|---:|---:|---:|---:|
|Ohio 2012|19 / 1,933|12|0.0%|5.26%|5.26–10.53%|
|Ohio 2019|473 / 1,509|12|14.1%|17.97%|15.86–21.56%|
|Pennsylvania 2012|2,358 / 4,142|24|48.8%|11.58%|10.05–16.96%|
|Pennsylvania 2019|2,293 / 3,543|24|49.8%|7.37%|5.71–12.34%|

Gap is the median of per-record median gaps. Lower risk endpoints count first detections by actual elapsed month 60, with undetected observations counted as later. Upper endpoints permit onset immediately after the last nonpoor observation. Counting releases as one-year increments gives the preceding column. The two clocks differ even for a single set of records.

|Analysis|Ohio D (%)|Pennsylvania D (%)|
|---|---:|---:|
|Primary|10.148|3.908|
|Keep releases 0,2,4,6|7.400|3.482|
|Alternate visits plus final|8.879|3.525|
|Expand month endpoints by one|9.725|0|
|Expand by six|6.765|0|
|Allow improvements and deck or surface code changes|0|3.688|
|No visit gap over 30 months|9.935|3.984|
|Common age, owner and material mix|8.889|4.553|

The joint prediction failed. Ohio exceeded the 2% threshold but had fewer than 100 early records and alternate releases did not halve D. Pennsylvania exceeded the predicted upper threshold of 2%. For composition, strata used four age bands, state highway ownership and a concrete-material indicator. The totals of the smaller counts per stratum were 19 and 2,008 respectively. Standardization leaves many unobserved differences. Thinning held eligibility fixed and could only enlarge compatible intervals. It removes available information without reproducing any behavioral response to changing inspection rules.

![Pennsylvania sensitivity to thinning and phase uncertainty](figure.svg)

## Why a maintenance screen failed in Ohio

An [exploratory audit](changes.csv) of 1,126 early Ohio records passing the broader screen found 1,095 item 108 changes from release 2017 to 2018 versus 15 the year before. The most common change was 600 to 6NN (489 cases). Of 863 switches to an NN suffix, 782 had unchanged deck ratings. The coding guide distinguishes none and inapplicable. The simultaneous changes suggest reporting differences but give no ground truth about work performed.

The [follow-up plan](precision-plan.md) allowed the final 2018 suffix to change to NN, requiring the same wearing surface, deck type, monotone scores and all other original criteria. This yielded 516 versus 473 records and D=0, meeting the diagnostic predictions. Holding only the first item 108 character stable in both eras while retaining the other screens gave 615 versus 492 and again D=0. Different screens change the population. Neither recovers a known untreated cohort.

## Why days matter in Pennsylvania

Under synchronized inspection phases, elapsed time is continuous and the allowed interval is (L,U]. This gives the original overlap graph because endpoints are integer months. At month 48 in the early cohort, 232 of 2,358 records had reached poor and 251 could have. In the later cohort those counts were 129 and 136 of 2,293. Thus the minimum excess early probability is

    232/2358 − 136/2293 = 0.0390775184.

There were 88 early upper boundaries and 139 late lower boundaries exactly at 48. Even a tiny phase allowance can let these two groups share mass.

In the [diagnostic model](precision.py) a visit's position in its month can deviate from the midpoint by up to b months for the baseline and f months for subsequent visits, each below half a month. Use equal month units and allow phase assignments to vary across the divisible conditional probability mass. This is an idealized continuous clock. It does not fix actual days or constrain phases by weekday or inspection team. For e=b+f the possible elapsed onset times are exactly (L−e,U+e] restricted to positive times. The bounding visits can move relative to baseline in either direction by e, and every intermediate translation is feasible by shifting all follow-ups together. If L=0 at baseline the lower bound stays zero. Pool all times above 60.

**Threshold.** For 0≤e<1, the overlap graph can change only on leaving zero and on exceeding one half. Before tail pooling two intervals meet just when the larger L minus the smaller U is less than 2e. That difference is integer or unbounded below. Tail pooling also joins two intervals if both U+e exceed 60, a condition constant over 0<e<1. Thus D is constant on each of {0}, (0,0.5] and (0.5,1). Endpoints open on the left make the half-month equality belong to the middle range.

The diagnostic prediction that a displacement of 0.01 month would suffice for equality **failed**. Varying just baseline or just follow-up by that much left

    D = 144/2358 − 136/2293 = 0.0017577559.

For 0<e≤0.5 the witness is 47+e months. The 88 early tied upper boundaries drop out and the late possible count remains 136. D reached zero at b=f=0.49. Checks at e=0.50 and 0.51 added after deriving the threshold agree with the formula. The registered integer-grid ±1 expansion and this continuous perturbation address different assumptions. Concentrating probability close to tied boundaries may be physically unrealistic. Feasibility is a weak statement allowing such concentration.

## Interpretation

On these histories, date precision could matter more than discarding every second release. No change in the median inspection gap between eras was established within either state. The experiment does not identify an effect of changing inspection policy. A useful follow-up would link dated inspection reports with independent maintenance logs and test how concentrated transitions would have to be to explain the observed differences. There is no population significance claim or independent validation of the post-result controls. The finite ranges describe uncertainty conditional on the selected histories.

[Reproduce](README.md) · [Sources and prior work](sources.md) · [Independent review](review.md). AI-generated methods note. A potential venue after external validation is the *Journal of Bridge Engineering*.
