# How much does spectral averaging change a seasonal FAPAR contrast?

*Three Sentinel-2B footprints and a conditional test of spectral moments*

**Contains modified Copernicus Sentinel data 2021.**

## Abstract

Applying a nonlinear vegetation response to mean spectra gave seasonal differences at least 0.02 away from mean fine-pixel responses in 69 of 393 California valley cells and 86 of 381 Iowa cells at 400 m. No cell there or among 100 retained Sierra Nevada cells reversed a loss of at least 0.02 into a nonnegative change. The registered sign prediction failed. Projected-variance corrections improved average agreement in every panel but failed to halve error. In a separately planned test, we changed the relative weights of paired July and September spectra while preserving both dates' band means and within-date covariances. In 195 valley and Iowa cells, the mean maximum possible shift of the seasonal contrast was 0.00119, below the 0.00681 mean error remaining after correction. This is conditional on known spectral support and weight limits. The data do not establish vegetation loss or uncertainty in a physical canopy measurement.

## Why order matters

FAPAR describes the fraction of photosynthetically active radiation absorbed by vegetation. A spatial mean of a nonlinear response need not equal that response applied to a mean spectrum. Even if the discrepancy is large at each date, it cancels from the change when constant over time. [Canopy FAPAR scaling](https://doi.org/10.1109/IGARSS.2014.6946546), [nonlinear retrievals](https://doi.org/10.1080/01431161.2012.716537), [Taylor corrections for LAI](https://doi.org/10.3390/rs10020221) and [area-averaged NDVI](https://doi.org/10.3390/rs4010160) provide precedent. Our questions concern a two-date contrast, directional conflict under matched support, and how sensitive an average can be to changing the weights of known spectra when their moments are fixed.

## Fixed paired scenes

The [primary protocol](protocol.md) specified three 8 km squares, in California's Central Valley (11SKA), Iowa (15TVG) and the Sierra Nevada (11SLB). The latter two were held back until the first analysis was frozen. The labels indicate locations, without verified land-cover classes. We used Sentinel-2B Level-2A scenes of July 20 and September 18, 2021 with the same orbit at each site. Nominal pairing uses identical UTM footprints. Native 10 m B03 and B04 were averaged in aligned 2 × 2 squares. B05, B06, B07, B8A, B11 and B12 used 20 m samples. Every retained pixel had scene classification 4 or 5 and valid positive reflectances no larger than one at both dates. Every eligible cell retained at least 90% of its 20 m grid. We checked input transforms and offsets. [Sources](sources.md) give full identifiers and attribution.

We used the published [Sentinel Hub FAPAR script](https://custom-scripts.sentinel-hub.com/custom-scripts/sentinel-2/fapar/) before display quantization. Its documentation identifies omitted validation relative to SNAP. View zenith, solar zenith and relative azimuth inputs were standardized at 5°, 35° and 90° respectively. This controls only the algorithm's angle inputs. It cannot remove illumination, atmospheric or surface anisotropy effects from reflectance. The response is a model score. Negative output is physically inadmissible and motivates the clipping check.

For fine spectrum x write the model as

    f(x) = c + Σ bⱼ tanh(zⱼ),     zⱼ = aⱼ + wⱼ·x.

The five linear arguments incorporate the input normalization and fixed angles. In each cell F is mean f(x), C is f(mean x), J=F−C and Δ is September minus July. We compared ΔF and ΔC using exactly the same pixels. If spectra are replaced with mean x + α(x−mean x), the mean spectrum is unchanged and the response average goes from C at α=0 to F at α=1. This is a synthetic mixing check, distinct from the observed two-date comparison.

## Primary results

|Panel|Paired pixels out of 160,000|Eligible 400 m cells|Absolute ΔJ ≥0.02|Opposite signs|Strong conflict|
|---|---:|---:|---:|---:|---:|
|Valley|158,683|393|69|13|0|
|Iowa|156,181|381|86|0|0|
|Sierra|111,945|100|0|1|0|

![Differences between seasonal fine and coarse responses](figure.png)

**Figure 1.** Blue indicates a more positive change with fine retrievals than with retrieval on the cell mean. Gray cells did not pass paired coverage. Scales saturate at ±0.05. Granule cloud percentages below 4% did not ensure local coverage, especially in the Sierra panel.

The protocol required at least 5% of cells affected at 0.02 **and** at least one strong conflict in the valley and at least one transfer setting. Strong conflict meant either ΔF≤−0.02 and ΔC≥0, or the reverse. Neither direction occurred and no exact zero ties occurred at 400 m. The smallest panel just met the coverage gate. We detected differences in magnitude but failed to demonstrate the predicted switch from substantial decline to no decline.

|Sensitivity|Valley affected / eligible|Iowa|Sierra|
|---|---:|---:|---:|
|Clip output to [0,1]|69/393|86/381|0/100|
|Inside spectral normalization ranges|59/351|73/368|0/98|
|Use metadata solar zenith|70/393|75/381|0/100|
|Class 4 only|1/18|9/83|0/5|
|200 m|190/1,567|212/1,528|3/541|
|800 m|26/99|32/92|0/12|

The valley had 34,085 negative fine outputs in July and 26,770 in September. Iowa had 58 and 158, Sierra 665 and 431. None exceeded one. July/September counts outside at least one band normalization interval were 5,880/1,248, 352/1,566 and 561/341 respectively. Output clipping left the primary threshold counts unchanged. It introduced 30 valley ties and gave 18 strict opposite signs there. Two strong conflicts arose with metadata sun at 400 m and two at 200 m in the valley, each with a decline in C. These are separate sensitivities. Restricting to class 4 alone changed the population substantially. Non-vegetated surfaces contribute to the mixed-cell response.

The synthetic mixing prediction also failed. Maximum excursions outside the endpoint range at α=¼, ½ or ¾ were 0.003907, 0.001158 and 0.000529 respectively, below 0.005 in all panels. Two valley cases exceeded that cutoff under clipping. Only the three stated interior points were tested.

## Projected variance

Let hⱼ=tanh(mean zⱼ). A second-order estimate of J is

    J₂ = −Σ bⱼ hⱼ(1−hⱼ²) Var(zⱼ).

Here Var(zⱼ) uses the full population covariance of x projected onto wⱼ. The diagonal control drops cross-band covariances. The first-order departure averages to zero. Since the absolute third derivative of tanh is at most two, Taylor's theorem gives

    |J−J₂| ≤ Σ |bⱼ| mean |zⱼ−mean zⱼ|³ / 3.

Sum date bounds for seasonal error. This is valid before clipping. Mean seasonal bounds were 0.4280, 0.3515 and 0.0590, too loose to certify a 0.02 threshold on average.

|Mean absolute error against ΔF|Valley|Iowa|Sierra|
|---|---:|---:|---:|
|ΔC|0.00990|0.01210|0.00227|
|ΔC + ΔJ₂|0.00678|0.00647|0.00118|
|Diagonal-only correction|0.03084|0.02975|0.00739|

The full correction missed its 50% error reduction target in each panel. The diagonal control was worse than leaving ΔC unchanged. The affine negative control agreed within 2 × 10⁻¹⁴ over all variants. On every 997th paired pixel a scalar logistic calculation agreed within 1.4 × 10⁻¹⁵ using the same extracted coefficients. [Separate calculations](review.md) confirmed primary counts and errors.

## How uncertain is ΔF with moments fixed?

The [follow-up plan](moment-plan.md) addressed a different question prompted by the failed correction. Keep the n observed pairs of spectra and vary their area multipliers between zero and two, preserving total area and selected moments. A bounded change in these weights does not add spectra or model atmospheric errors. It probes how sensitive fine retrievals are to redistributions among known spectral histories.

Write y for the vector of September minus July fine responses and A for a matrix whose rows are features of the corresponding spectra. Include the constant in A. With area multipliers 1+u, preserving A means Aᵀu=0. The largest deviation D from the nominal mean equals

    max { yᵀu/n : |uᵢ| ≤ 1, Aᵀu=0 } = min_β Σ |yᵢ−(Aβ)ᵢ| / n.

The feasible set is symmetric so the same D applies in either direction. Subtracting any fitted polynomial Aβ leaves the objective unchanged. Maximizing the residual product over the box gives the absolute sum. Minimizing that upper bound is exact by linear programming duality since the primal is feasible and bounded. This [standard duality](https://doi.org/10.1007/978-1-4684-8574-5_6) permits direct verification of a candidate reweighting and an upper bound from any fit, even a least-squares fit.

Four cases distinguish the summaries and weight constraints:

1. D1 uses a common weight vector and both dates' means.
2. D2 uses separate weights per date, preserving each date's means and all within-date second moments. The radius is the sum of the two single-date radii.
3. D3 preserves those same moments under common weights.
4. D4 adds the cross-date products to D3, giving 153 terms including the constant.

D3 is bounded by both D1 and D2. D4 is bounded by D3. The [planned runtime fallback](moment-plan.md) applied because a four-cell pilot extrapolated to 351 seconds versus a 300-second limit. We used every fourth eligible cell, from the first in row-major order, at each site. Thus spatial patterns could affect these summaries.

|Panel|Cells|Mean D1|Mean D2|Mean D3|Mean D4|Mean D4 clipped|
|---|---:|---:|---:|---:|---:|---:|
|Valley|99|0.00526|0.00217|0.00107|0.00067|0.00098|
|Iowa|96|0.00716|0.00216|0.00132|0.00092|0.00092|
|Sierra|25|0.00594|0.00230|0.00108|0.00084|0.00084|

Across valley and Iowa, mean D3 was 0.001194 versus 0.006810 remaining mean absolute correction error. This met the first follow-up condition. The second required D4 of at least 0.005 somewhere in those panels. It failed. The largest raw D4 among 220 cells was 0.002925 in Iowa (row 200, column 20). Its [verified reweighting](moment-check.txt) put the signed contrast between −0.388360 and −0.382509. No raw D4 interval spanned both signs. After clipping, seven valley intervals did, with clipped D4 still below 0.00433. Sign near zero and material loss are distinct questions.

We centered and scaled bands and used singular vectors with a relative cutoff of 10⁻¹². No columns were dropped. The largest scaled design condition number was about 147,457. Across all tests the largest original moment discrepancy was below 2.4 × 10⁻¹⁰, and the largest primal–dual gap was below 4.9 × 10⁻¹¹. There were no nesting violations. A raw-scale refit of the largest D4 witness gave both extrema consistently. These are numerical checks without directed rounding.

A [separate analysis](upper-plan.md) planned while the diagnostic was running tested all 874 eligible cells. Least-squares residuals gave upper bounds below 0.005 in 873. Only Iowa (300,380), outside the subset, needed refinement. There D4 was 0.00498102. This narrow margin is specific to the algorithm and inputs. The all-cell check covers the raw response only.

## Implications and limits

For these fixed spectra and relative-area bounds, the error remaining after the variance correction can exceed the entire range of some moment-preserving changes. This does not imply an estimator using moments alone can recover ΔF on arbitrary spectra. The support, mask and weight constraints are additional information. Even on this support preserving only means gave substantially wider ranges. Keeping cross-band terms matters in both the approximation and sensitivity analyses.

The registered predictions all failed at least one requirement. These results describe selected scenes without an independent sample of sites, pixel-level inference or an external canopy reference. Nominal co-registration, illumination, atmospheric residuals, mixed pixels and class changes could all affect the seasonal contrast. A field comparison would need measured canopy absorption and registration and illumination controls. The principal computational lesson is to test aggregation order on identical footprints and report the frequency of invalid values before interpreting any map of decline.

[Reproduction](README.md) · [Data and prior work](sources.md) · [Review](review.md). AI-generated methods note for specialist evaluation. A possible venue is *Remote Sensing*.
