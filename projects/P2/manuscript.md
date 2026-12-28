# Mineral rankings under shared wavelength drift and independent channel tolerances

Methods note for review • 2026-12-28 UTC

## Abstract

We asked whether allowing every spectral channel a separate center displacement creates wrong mineral alternatives excluded by a common displacement. Across 12 held-out shortwave infrared specimens, the original prediction failed. No additional wrong label appeared at the tolerance needed to match the correct template with shared drift. In synthetic blends, the two models sometimes reversed the ranking of one selected diopside–actinolite pair. A test using six previously unseen contaminants failed to associate reversals specifically with nominal hydration. A spectrally flat component also produced reversals. Transforming the gain and baseline constraints to preserve the neutral reference eliminated the observed kieserite reversals on a one-percentage-point grid but increased the pooled count for three nominally anhydrous controls. This identifies a model-dependent ambiguity. It supplies no evidence that a particular instrument actually confuses the minerals.

## Motivation and specimens

[Instrumental wavelength distortions](https://doi.org/10.1109/TGRS.2010.2064326) complicate spectral matching. A single calibration offset and an interval of offsets per channel can have the same wavelength limits yet admit different spectra. [Expert systems](https://doi.org/10.1029/2002JE001847) use much richer evidence than a small template library. We isolate the consequences of these two uncertainty models for a deliberately restricted rule.

We froze [25 measured ASD spectra](selection.csv) from the [USGS Spectral Library v7](https://doi.org/10.5066/F7RR1WDJ), including one template and a different specimen ID per query for 12 labels, plus gypsum. We used absolute reflectance sampled at 2100–2400 nm every 5 nm. Candidate centers may shift by up to 6 nm, with piecewise linear interpolation on the nominal 1 nm library grid. These spectra already include instrumental broadening. The synthetic shift changes alignment alone. Grid spacing does not establish optical resolution. The [archive log](sources.md) describes the pinned mirror, checksums, related software and gaps in access.

## A continuous comparison

For each template x, minimize maximum absolute reflectance error over the 61 channels between the query y and

    a x(λ + δ) + b + c (λ−2250)/150.

The gain a lies in [0.5,1.5], offset b in [−0.30,0.30] and slope coefficient c in [−0.10,0.10]. These are stress-test choices. The baseline uses δ=0. For one common shift, write δ=k+f in each of the twelve integer cells. Replace af by h subject to 0≤h≤a. With xₖ=x(λ+k), the adjusted signal before adding the affine baseline is axₖ+h(xₖ₊₁−xₖ). Optimizing the residual bound is a linear program in each cell. Taking the smallest optimum covers the entire interval. For independent shifts, continuity makes every value between a channel's minimum and maximum shifted reflectance attainable. Its two one-sided error constraints need only these extrema. Gain and baseline must still agree across channels.

The [protocol](protocol.md) defines a diagnostic tolerance per query equal to the correct template's shared-shift error. A wrong candidate counts as added when it falls at least 10⁻⁶ below this threshold under independent shifts and at least 10⁻⁶ above under a common shift. True labels enter this diagnostic. The separate nearest-match test simply ranks scores and requires a margin above 10⁻⁶. We checked synthetic shifts of ±2.5 nm on templates, reconstructed residuals, verified dual bounds and compared against an [independent game formulation](review.md). The maximum difference across 432 primary scores was below 5.1 × 10⁻¹⁰ after rounding.

## A failed primary prediction

We predicted added alternatives for at least three queries, including one otherwise unique match. There were **zero**. Deleting each label in turn did not change this result. At a common tolerance of 0.02 reflectance, shared and independent fits each admitted six correct query–template pairs and nine incorrect pairs out of 132 possible wrong pairs. Shared and independent fits each ranked six of twelve correctly. Fixed wavelengths ranked seven correctly. One large score difference illustrates why the decision threshold matters. For calcite WS272 against talc GDS23, the [certified errors](witness.txt) were 0.21873 shared and 0.16987 independent. Both far exceeded the correct calcite shared score of 0.02778.

|Comparison|Nearest hits fixed / shared / independent|Queries gaining an alternative|Previously unique among those|
|---|---:|---:|---:|
|Primary|7 / 6 / 6|0|0|
|Shifts limited to ±2 nm|7 / 6 / 6|0|0|
|20 nm spacing|6 / 6 / 6|0|0|
|No gain or baseline adjustment|4 / 4 / 4|1|0|
|15% gypsum blend|8 / 7 / 6|1|1|

In the last diagnostic the query was 85% of each measured spectrum plus 15% gypsum HS333.3B. For diopside HS317.3B the shared model favored diopside HS15.3B over actinolite HS116.3B by only 0.000194. Independent shifts instead favored actinolite by 0.003533. The [rational certificate](gypsum.txt) checks both. The unmixed query already ranked actinolite ahead of its labeled mineral. This selected case cannot establish a general degradation from mixing.

## Transfer and constraint sensitivity

We [registered](transfer-plan.md) a test using six unopened contaminant spectra on the same selected host and candidate pair. The synthetic areal mixture is (1−α)y + αz for host y and contaminant z with α from zero to 0.40. A reversal requires diopside to lead under shared shifts and actinolite to lead under independent shifts, each by more than 10⁻⁶. We predicted at least one percentage point of reversing blend fractions for at least one water- or hydroxyl-bearing label and less than one point for each nominally anhydrous control.

To bound the total length, we solve each cell at endpoints of a blend interval. Its constraints depend affinely on α. Interpolating feasible solutions gives an upper chord for the optimum. A feasible dual bound remains an affine lower bound as α varies. We bound each cell below by the better of its two endpoint supports' minimum values, and above by the larger endpoint feasible error. Taking minima over cells preserves valid bounds on shared scores. We certify a reversal only where both required gaps hold throughout and certify absence where at least one gap fails throughout. Subdivision limits unresolved length. A [solver-free checker](verify.py) verifies these inequalities with integers. A second calculation reproduced all 246 transfer grid classifications. Neither numerical agreement nor exact conditional certificates validate the underlying reflectance model.

|Added component|Verified reversing length in percentage points, outward rounded|Grid count, original|Grid count, transformed|
|---|---:|---:|---:|
|Kieserite|17.58–17.63|18|0|
|Jarosite|0|0|0|
|Carnallite|6.01–6.05|6|0|
|Thenardite|3.01–3.05|3|5|
|Halite|2.95–2.99|3|5|
|Celestite|3.17–3.21|3|5|
|Gypsum, motivating case|3.76–3.80|4|14|
|Neutral reflectance 0.5|5.37–5.41|5|0|

All three nominally anhydrous controls exceeded one percentage point, rejecting the joint transfer prediction. At 15% contamination none of the six new mixtures reproduced the full-library gypsum reversal. At the automatically selected 18.5% kieserite example, diopside led the full library under shared shifts and actinolite under independent shifts. [Rational bounds](reversal.txt) give scores of 0.021151 and 0.023243 for the two templates respectively under the shared model, compared with 0.020312 and 0.014220 under independent shifts.

![Reversing intervals for original bounds with separately measured grid reversals under transformed bounds](figure.svg)

**Figure 1.** Bars show intervals proven to reverse the two-candidate ranking. Unresolved lengths per row total less than 0.04 percentage points. Dots show a separate diagnostic at 41 equally spaced fractions, including endpoints. The first three rows are the nominal water- or hydroxyl-bearing group, the next three the nominally anhydrous group. The final two are controls.

A neutral blend has no additional absorption features. Under fixed coefficient limits it still produced reversals. In an [exploratory follow-up](bounds-plan.md) we multiplied all coefficient bounds by 1−α and added 0.5α to the offset bounds. This changes every admissible fitted signal p into (1−α)p + 0.5α. Neutral-blend errors therefore scale by 1−α, preserving rankings. The transformed calculations agreed with inverse transformation of the observations within 5 × 10⁻¹⁵. We predicted that at least half the original kieserite reversals would remain and the anhydrous total would at least halve. Instead kieserite dropped from 18 to zero and the three controls rose from nine to fifteen. No original reversing grid point persisted on any path.

## Limits and implications

This small library uses one template per label. Grain size, measurement configuration, impurities and mineral-family variation can alter rankings even at zero drift. The synthetic mixtures share the selected host, and the independent-channel model permits very irregular displacement patterns. None of the tested bounds was estimated from instrument calibration. Verification applies to the decimal records and interpolation rule, with no model of laboratory noise. Nor do label names establish actual water content. The grid comparison cannot resolve all transformed intervals. We report finite conditional results without prevalence or statistical significance claims.

The main practical check is to accompany any asserted wavelength-driven reversal with the acceptance threshold, a neutral dilution control and the coefficient limits used for brightness and continuum. Independent channel tolerances reduced residuals in this experiment without adding wrong alternatives on the unblended panel. Even a verifiable reversal in a blend may depend on the chosen continuum constraints.

[Data and reproduction](README.md) · [Literature and archive references](sources.md). AI-generated draft for human review. Possible venue for a technical note is *IEEE Geoscience and Remote Sensing Letters*.
