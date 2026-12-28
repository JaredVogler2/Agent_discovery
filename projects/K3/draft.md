# A six-observatory test of common timing shifts under magnetic response changes

*Methods report for review. The comparison uses artificial shifts on field records and does not diagnose actual observatory faults.*

## Question

Can multiaxis records help distinguish an injected timestamp slip from changes in a magnetic response? A station-specific propagation delay acting identically on every axis would produce exactly the same data. We therefore limit the alternatives to static changes of axes, a vertical filter and imposed geographic timing gradients. The test concerns the ability to recover an added shift relative to the supplied observations, which may already include timing offsets.

Canonical correlation between magnetometer vectors has been used for [substorm networks](https://doi.org/10.1002/2015JA021456). [Orr et al.](https://doi.org/10.1029/2019GL082824) use the lag maximizing canonical cross-correlation as a measure of propagation. [Interstation transfer functions](https://doi.org/10.1002/eej.20035) also motivate a directional model. The present question is whether fitting out a geographic gradient helps or hurts one-station detection. Our geometric comparison builds on standard [pairwise delay structure](https://arxiv.org/abs/1601.04485) and [solution separation](https://doi.org/10.1002/navi.71).

## Data and methods

We requested eight UTC days of adjusted one-minute XYZ observations from the U.S. Geological Survey. The network comprises Boulder, Stennis Space Center, Fredericksburg, Fresno, Newport and Tucson. It spans much of the continental United States. These stations sample different local environments. This is a regional-to-continental test and cannot establish performance between adjacent instruments.

The [primary registration](protocol.md) specifies four development dates and four later held-out dates associated with magnetic storms. No activity filter selects blocks. We analyze six-hour blocks only when every station has complete vectors and full rank after differencing and centering. We fit on seven usable development blocks. March 17, 2015 returned missing sentinels at all sites and August 26, 2018 at Fresno. Two missing Tucson samples excluded the final November 4, 2021 block. September 8, 2017 contributed four blocks. A second host returned the same all-missing status for the 2015 Boulder and 2018 Fresno requests. Availability of this web product alone does not establish what instruments recorded.

On each of 15 pairs we maximize a shared-axis cosine (V), a frozen directional prediction score (F), or the mean of three squared canonical correlations (S). All work on centered first differences over minutes 12 through 347 within a block. Each lag from −5 to 5 minutes is a single shared shift of the three components. F uses a nine-input linear least-squares predictor from the earlier-listed station's three simultaneous components plus both neighboring minutes, trained separately for each pair across the development data. It is an offline comparator. S estimates subspace alignment separately at each lag via QR factorization and is invariant to invertible changes of coordinates at either station.

The 25 candidate patterns are no added shift and delays of ±1 or ±2 minutes at exactly one station. We score exact recovery of station and signed change, and count calls of nonzero shifts on the null. Raw chooses the closest candidate in Euclidean distance on the 15 pair delays. Plane first removes the best trend linear in longitude and latitude differences, using the same projection on candidate vectors. This represents uncertain propagation as a nuisance term. Neither geodetic coordinates in degrees nor a single plane should be interpreted as an estimated propagation law.

On held-out blocks the same injections are tested after (i) invertible static mixing at Fresno, (ii) replacing the Fresno vertical increment by 25% current and 75% previous increment, (iii) a longitude gradient of 0.08 minutes per degree and (iv) a latitude gradient of 0.18 minutes per degree. Fractional delays use linear interpolation. These perturbations are synthetic. Removing a plane in lag space need not undo interpolated waveform changes. The 24 nonzero changes in each block are highly dependent. We report proportions and sensitivity to leaving out a day without interpreting injections as independent samples.

## Qualification and robustness

The [proof](method.md) gives a worst-case guarantee under an explicit lag-error model. A call is qualified if the residual norm lies strictly below half the smallest candidate separation. As a [follow-up](robust.md) registered after development but before held-out scoring, allow k arbitrary pair corruptions, trimming k residuals and refitting the plane for each candidate. With k such corruptions the sharp radius is half the smallest distance between two candidate patterns after deleting 2k entries and optimizing the remaining plane. This is a continuous lag-space guarantee. It cannot establish the error level of a measured block.

| Arbitrary pairs | Raw radius | Plane radius |
|---:|---:|---:|
|0|1.1180|0.5247|
|1|0.8660|0.4045|
|2|0.5000|0.3130|

Radii are in minutes in Euclidean norm across retained pairs. Removing a geographically linear component narrows every guarantee. For each k the projected limiting example includes advancing Stennis one minute versus delaying Fredericksburg one minute. Under exact remaining lags, projected candidates can correct any two arbitrary corrupted pairs because distinct explanations disagree on at least five. Four deletions leave positive separation and five can hide every pair incident to one station. Synthetic ±20 minute pair errors passed all 2,250 single and 31,500 double corruption trials at three gradients. Independent Gram determinant calculations [reproduced the radii](review.md).

## Held-out results

The April 24, 2023 Tucson request contained only missing sentinels, also on a second host. This left 12 complete blocks from March 24, 2023, May 11, 2024 and October 11, 2024. The [independent covariance calculation](review.md) reproduced the primary subspace results.

| Lag score | Decoder | Correct among 288 added shifts | Calls on 12 nulls | Correct among qualified, including null |
|---|---|---:|---:|---:|
| Shared axes | Raw |135|8|50/50|
| Shared axes | Plane |125|8|25/25|
| Frozen directional | Raw |171|7|100/100|
| Frozen directional | Plane |149|7|100/100|
| Subspace | Raw |183|5|175/175|
| Subspace | Plane |182|5|175/175|

The unperturbed subspace baseline recovered 63.5% of injected changes, above the predicted half. Fitting a geographic gradient reduced this by 0.35 percentage points. The table also reveals frequent calls on unshifted blocks. Five null calls out of twelve would be problematic for routine use. These are false calls relative to the injection labels only.

![Recovery on development and held-out perturbations](recovery.png)

**Figure 1.** A. Forced recovery across lag scores, with thin vertical lines giving the range after omitting one held-out day. The frozen model was trained on the development blocks. B. Subspace recovery after separate interventions. Plotted values include every nonzero injection regardless of qualification.

The two geographic perturbations gave a larger difference. Subspace recovery rose from 109/576 with Raw to 333/576 with Plane, a 38.9-point gain. Gains after leaving out one day ranged from 34.9 to 40.9 points. Null calls fell from 24/24 to 11/24. Yet no subspace decision passed the radius rule in either gradient test. This is compatible with a better forced choice but insufficient evidence for a qualified decision. Interpolated time shifts can leave substantial residuals when each pair reports an integer lag and real spatial differences persist.

| Held-out day | Base Raw /96 | Base Plane /96 | Both gradients Raw /192 | Both gradients Plane /192 |
|---|---:|---:|---:|---:|
| March 24, 2023 |55|51|31|98|
| May 11, 2024 |76|81|45|135|
| October 11, 2024 |52|50|33|100|

Under static Fresno mixing, all 4,500 subspace lag choices matched baseline, as predicted. The frozen directional model fell from 149 to 61 correct with Plane. Its six qualified calls were all wrong and all came from one block. A small residual alone cannot validate the model. With the vertical filter, subspace Plane recovered 178/288 with 150 qualified decisions, all correct, and six null calls before qualification.

**Abstention and pair corruption.** In unperturbed subspace Plane tests the rule qualified 175/300 decisions, all correct. This passed both coverage and accuracy targets. These 175 decisions came from just seven blocks, each providing 25 variants. Allowing two arbitrary corrupted pairs left qualification unchanged, meeting the nondecrease prediction at equality. In the vertical-filter test it increased qualified decisions from 150 to 175, all correct. The projected two-pair rule did worse on gradients, with 274/576 forced recoveries and no qualifications. Robustness to isolated pairs does not ensure robustness to coherent shifts of a whole array.

**Directional diversity.** Higher diversity was defined by the upper half of the ratio of smaller to larger eigenvalue of the Boulder horizontal increment covariance. At the held-out median of 0.349, projected subspace recovery in the high group was 83/144 versus 99/144 in the low group. For gradients the figures were 143/288 and 190/288. There is no support here for assuming that more varied directions automatically improve timing recovery. A post hoc inspection found that all six blocks starting at 12 or 18 UTC passed qualification for every unperturbed subspace Plane case, compared with one of the six earlier blocks. This small, storm-phase-confounded observation requires new data before interpretation as a time-of-day effect.

## Limits and use

This experiment tests known injections on three selected held-out days. The geographic gradients are deliberately aligned with the fitted nuisance space, and the static transformation is deliberately inside the subspace score's invariance class. A dispersive or station-local effect can behave differently. The vertical filter is a stress control, not a fitted local induction model. Realistic induction attribution would require physical transfer measurements, independent timing references, and tests on closer and more varied observatories. Neither the observed conditional accuracy nor the adversarial bound licenses automated timestamp correction.

The useful result is the contrast between better forced recovery under geographic gradients and the simultaneous loss of all qualifying decisions. Candidate separation alone is insufficient for characterizing a clock diagnostic. Possible evaluation venue after wider tests is Earth and Space Science.

**Acknowledgment.** The results rely on observations collected at Boulder, Stennis Space Center, Fredericksburg, Fresno, Newport and Tucson. We thank the U.S. Geological Survey for supporting their operation and INTERMAGNET for promoting high standards of magnetic observatory practice (www.intermagnet.org).

[Sources and access limitations](sources.md) · [Code and replay](README.md) · [Independent review](review.md)
