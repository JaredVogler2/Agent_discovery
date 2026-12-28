# How much pointing uncertainty can erase the identity of a variable star?

Methods draft, 28 December 2026. Potential venue *Publications of the Astronomical Society of the Pacific*. Authorship and external review pending.

## Abstract

Consider a blended pair with known geometry and one variable component. Aperture flux and two first moments can locate the variable component through differences across spacecraft orientations, even with unknown motion at the signal frequency. We find an exact boundary for loss of that information. After eliminating motion, the range of projected host ratios determines the required amplitude tolerance. A second formula gives the smallest accompanying shift budget. For smooth responses the coherent residual is at most quadratic in separation and at most cubic for equal mean brightness. In simulations with eight Kepler masks and calibrated response functions, the host residual was nonzero across four quarters for all 288 quarter-pixel configurations. For a nominal signal of 0.001 of total flux and a relative amplitude tolerance of 1%, the smallest pointing budget permitting indistinguishable first-order predictions ranged from 0.0001240 to 0.0001555 pixel. Full pixel data retained larger differences. These are deterministic limits for the stated measurement model.

## 1. Motivation

A variable star moves the apparent center of a blend. Pointing changes can also change the measured brightness through aperture losses. [Makarov & Goldin](https://arxiv.org/abs/1603.06939) discuss both effects in Kepler observations. Difference images across quarters and fitting variability on pixels already provide powerful localization tools ([Bryson et al.](https://arxiv.org/abs/1303.0052), [Higgins & Bell](https://arxiv.org/abs/2204.06020)). Suppose only three summaries survive and a detector shift at precisely the same frequency cannot be excluded. How tight must independent motion constraints or source stability be to preserve host information? We study exact overlap before noise, using synthetic stars on archived detector geometries. [Search details](sources.md) give related work and access limitations.

## 2. Measurement model and discrimination

The mean fluxes before aperture loss are 1−f and f. In quarter q the known stars lie at offsets ±d e_q/2 from the midpoint for detector unit vector e_q. Let h±,q denote the measured responses to unit flux. Use selected pixels, or their sum and two raw spatial first moments. The latter can also be obtained to first order from flux F and centroid C since δ(FC)=F₀δC+C₀δF. Under equal independent unit pixel variance, whiten the three rows by using orthonormal columns spanning the pixel vectors 1, x, y and taking their inner products with the image.

At a fixed frequency the complex harmonic is modeled as

    y_q = a h_source,q + D_q j_q ,
    D_q = (1−f) ∇h−,q + f ∇h+,q .

Here ∇ gives two detector position derivatives, a is common across quarters and j_q has two complex components. Static positions, response, flux calibration and mixture are held fixed. The shift is common to the stars within an explanation and unknown across explanations. Real response matrices act separately on both quadratures.

With Q quarters define L as the distance from stacked h+ to the span of stacked h− and the block-diagonal D, divided by √Q. Injecting amplitude a leaves RMS residual |a|L against the other host with unrestricted shifts. This normalization compares like noise metrics. Projecting onto summary rows contracts the norm for every choice of fitted coefficients, so the pixel residual cannot be smaller.

**Ratio criterion.** With three summaries and invertible [h−,q D_q], take either unit normal n_q to D_q. Let X_q=n_q·h−,q and r_q=(n_q·h+,q)/X_q. Removing the two shifts and fitting one common amplitude by least squares yields

    Q L² = Σ X_q² (r_q − r̄)² ,    r̄ = Σ X_q² r_q / Σ X_q² .

Consequently one quarter, repeated identical geometry, or independent fitted amplitudes per quarter destroy discrimination. Multiple orientations help only if the ratios vary. For instance, with a reflection-symmetric response and mask under central inversion about the midpoint and f=1/2, the fluxes agree and the flux derivative vanishes. If the remaining two derivative rows are independent, all moment differences can be absorbed by shifts for every rotation.

**Small separations.** Write H(s) for stacked unit responses along the quarterly directions, E for stacked e_q and P(d) for orthogonal projection away from [h− D]. For three continuous derivatives, Taylor expansion gives

    H(d/2) − H(−d/2) − d D(d) E
      = (1/2 − f) d² H″(0) − d³ H‴(0)/12 + o(d³).

This follows by weighting the directional derivatives at −d/2 and d/2 by 1−f and f. Applying P(d) leaves precisely the host residual vector. Thus L=O(d²), or O(d³) at f=1/2. If the design has full column rank at zero, P is continuous there. The respective leading powers are exact if P(0)H″(0) or P(0)H‴(0) is nonzero. Likewise the known-pointing residual is linear to leading order if the component of H′(0) perpendicular to H(0) is nonzero. These conditions matter even with a smooth detector. A bicubic spline also need not be three times continuously differentiable at knots.

## 3. Sharp boundary with drift

Allow either host's complex amplitude in any quarter to differ from its own nominal value by at most a fraction ε<1 of that nominal modulus. Let the two nominal moduli be A>0 and Ac. For the positive ratios in this study solve

    h+,q = r_q h−,q + D_q w_q .

Invertibility forces the actual amplitudes a_q, b_q and shifts under equal observations to satisfy b_q=r_q a_q and j−,q−j+,q=a_q w_q. Triangle inequalities require

    r_max (1−ε)/(1+ε) ≤ c ≤ r_min (1+ε)/(1−ε) .

A nonempty interval is sufficient with unconstrained shifts. The smallest tolerance is therefore

    ε* = (√r_max − √r_min)/(√r_max + √r_min).

For example take c=√(r_max r_min), real positive nominals, a_q=A·2c/(c+r_q), b_q=r_q a_q. Both relative deviations have magnitude |c−r_q|/(c+r_q)≤ε*. Split the shift difference equally and oppositely. This proves sharpness even for complex amplitudes.

**Joint bound.** An independent [post-result analysis](review.md) further minimizes the shift at a given feasible ε. Write c_min for the left endpoint above. The smallest bound on the norm of each shift in either explanation is

    J* = A(1−ε)/2 max_q { ‖w_q‖₂ max(1,c_min/r_q) } .

Indeed |a_q|≥A(1−ε)max(1,c/r_q), increasing weakly with c, and at least one shift has norm ≥|a_q|‖w_q‖₂/2. Choose c=c_min and take the lower amplitude bounds as positive real values. The interval condition ensures both upper bounds. Splitting shifts as above attains equality. These are existential ambiguities at fixed nominal plus modulus. They need not apply to every measured signal, particularly if its actual motion is constrained independently.

## 4. Experiments

The [primary plan](protocol.md) preceded scoring. The [second plan](drift-plan.md) specified the amplitude witness and nonlinear test after primary outcomes. The joint optimization was added during review. The reviewer received the same interpolated templates before the primary results and computed an independent cross-product solution. The investigator received those independent numbers during the analysis. This provides an implementation check sharing the input model.

Set A uses Q1–Q4 masks from KIC 11442793 and B from KIC 8462852. No measured fluxes enter. We take optimal-aperture bit 2, retaining pixels within 3.75 pixels along either axis of the reference point. Counts are 8,6,7,6 and 20,26,5,34, excluding eight and one pixels respectively from B quarters 2 and 4. We invert the local sky matrix for each direction and normalize in detector coordinates. Thus d is fixed in pixels, ignoring small plate-scale variations. For each detector output we combine five [Kepler PRF](https://arxiv.org/abs/1001.0331) arrays with inverse-distance weights at the reference point, flooring distance at one detector pixel. Normalize to unit grid integral and interpolate on the centered 0.02-pixel grid by bicubic splines. Controls use smoothing of width 0.06 pixel or a pixel-integrated circular Gaussian of σ=0.75 pixel.

For each set, response, f=0.2 or 0.5, six separations and 72 directions in steps of 5°, we removed shifts by singular value decomposition. At d=0.25 we also generated the section 3 witness at A=0.001 for each empirical response. To check linearization we modulated both positions by their shared shift times a cosine and one brightness by its amplitude times that cosine. We recomputed spline images at 64 uniform phases and extracted the first cosine coefficient. Only the fundamental was compared.

## 5. Results

![Gaussian rates and empirical coherence tolerances](figure.png)

**Figure 1.** Solid curves show mask set A and dotted curves B. Left, direction medians with known or free pointing. Right, exact amplitude tolerance for overlap with unconstrained pointing, with a 1% reference line. Directions along these curves are dependent deterministic tests.

For Gaussian responses median log₂ residual ratios over 0.04→0.02 and 0.02→0.01 pixel were 2.000–2.006 at f=0.2 and 3.000–3.001 at equal brightness. Known-pointing values were 0.9996–1.0000. All met the ±0.1 targets. Across all 5,184 cases the local moment design condition number never exceeded 3.67. Single-quarter, repeated Q1 and independent-amplitude moment residuals stayed below 2.3×10⁻¹⁶. The steady single-star jitter control recovered injected coefficients within 5×10⁻¹⁸. No template sampled nonpositive flux.

**Table 1.** Empirical PRF at 0.25 pixel. L columns are directional medians. Gain is the median of paired pixel-to-moment ratios. The final column is the largest ε*.

|Set|f|Known pointing, moments|Free, moments|Free, pixels|Gain|Max ε*|
|---|---:|---:|---:|---:|---:|---:|
|A|0.2|0.08646|0.001352|0.01367|9.95|0.461%|
|A|0.5|0.08646|0.000990|0.00369|3.20|0.438%|
|B|0.2|0.04963|0.001955|0.01360|8.35|0.924%|
|B|0.5|0.04963|0.000753|0.00460|6.10|0.448%|

All 72 directions per group had moment L above 10⁻⁷ yet below one tenth of the known-pointing distance. Every median gain exceeded three. Reversing the injection changed the four median L values to 0.001365, 0.000990, 0.001971 and 0.000753. Pixel residuals stayed positive even freeing each quarter's amplitude. Smoothing changed the gains to 12.04, 5.47, 9.96 and 7.61. The equal-brightness A median L fell to 0.000455, indicating sensitivity to fine calibration structure.

All 288 empirical witnesses fit within 1% and 0.0003 pixel, with linear moment mismatch below 1.6×10⁻¹⁹. Only 18 fit 0.1% at that shift limit, all in equal-brightness A. With smoothing 43 fit, also confined to A. At 1%, [sharp optimization](overlap.txt) gave J* from 0.000124019 to 0.000155475 pixel on empirical templates. Thus even alternative witnesses fail at 0.0001 pixel. Both shift-limit conclusions survive smoothing.

The nonlinear fundamental moment mismatch was at most 0.000173 times the coherent baseline A L on empirical templates, below the 0.01 target. All smoothed cases passed too. Doubling the phase count for the first and last directions changed tested mismatch norms by less than 2×10⁻¹⁷. The same empirical witnesses left pixel mismatch from 2.31×10⁻⁶ to 2.79×10⁻⁵ in total-flux units. This last comparison holds the witness fixed.

## 6. Scope and interpretation

The limits suggest comparing an independently measured pointing budget at the candidate frequency with J* before treating a weak cross-quarter signature as evidence for one host. A smaller budget rules out exact ambiguity under the model. It does not establish detectability. At nominal amplitude 0.001 the median coherent moment residuals are only about 10⁻⁶ of combined flux in this metric. Neither the frequency of such motion nor mission noise was measured. The model allows different shift phases between rival explanations, assumes equal white pixel variance, known geometry and calibration, and neglects saturation, other blends, cadence gaps, trends and nonlinear harmonics outside the fundamental. Extra stars constraining common motion could change the inference. Changes in aperture, orientation and response occur together, so their separate causal contributions are unresolved.

The two mask sets are convenience cases. There is no sampling distribution over detectors or host stars. The full sweep, reverse fits, numerical controls and smoothing sensitivity quantify conditional variability. No significance tests or data-selected direction thresholds were used. A prospective validation would inject signals into measured pixel residuals with telemetry-based shift constraints, benchmark competing localization methods and use independent masks.

[Reproduction and files](README.md) · [References and archive terms](sources.md) · [Independent review](review.md)

This paper includes data collected by the Kepler mission. Funding for the Kepler mission is provided by the NASA Science Mission Directorate. Some of the data presented in this paper were obtained from the Mikulski Archive for Space Telescopes (MAST). STScI is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555.
