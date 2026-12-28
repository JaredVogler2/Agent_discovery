# Wavelength order can preserve the full temperature contrast of a reddened emission spectrum

Methods draft, 28 December 2026. Candidate venue *Monthly Notices of the Royal Astronomical Society*. Authorship and external review pending.

## Abstract

A foreground extinction correction can make a multi-temperature excitation diagram appear more nearly linear. We give an exact line-selection criterion that preserves the entire uniform log-flux distance to the nearest isotherm. Suppose rival screens differ by a function with at most r changes of monotonicity. In wavelength order, each endpoint energy must alternate with each interior energy on a subsequence of at least r+3 lines. This is sufficient and, for the full class of such screen pairs, necessary for preservation for every thermal mixture. Power-law screens with unknown amplitudes and exponents satisfy the one-turn hypothesis. Our primary practical prediction failed. Among 35 eligible simulated molecular hydrogen panels from 1.5 to 2.8 μm, five met the order criterion and their largest log distance was 0.0211 against a target above 0.10. A follow-up on the same catalog found a distance of 0.2914 just beyond the cutoff. Isolation from neighboring lines made the required wavelength coverage resolution dependent.

## 1. Question and model

Lines sharing an upper level provide an extinction diagnostic because their intrinsic ratios are fixed. Examples include the 1–0 Q(3) and S(1) analyses in [Orion](https://arxiv.org/abs/1604.04651) and [NGC 2071-IR](https://arxiv.org/abs/1903.03583), and joint S- and Q-branch analysis of [HOPS 370](https://arxiv.org/abs/2610.38192). [PDRTpy](https://raw.githubusercontent.com/mpound/pdrtpy/master/pdrtpy/tool/excitation.py) implements one- and two-temperature fits with extinction. We ask when uncertainty about extinction costs exactly zero in a worst-case log-error test. This question concerns the choice of lines before collecting fluxes.

Take optically thin, resolved emission at distinct wavelengths λᵢ. Divide each energy flux by its Einstein rate, photon energy and upper-level multiplicity. With thermal populations, the natural logarithm of this quantity has form

    F(Eᵢ) − k(λᵢ),       F(E) = log Σⱼ cⱼ exp(−βⱼ E) .

Excitation energy E is in kelvin. βⱼ=1/Tⱼ>0 and cⱼ>0 absorb the separate temperatures and column normalizations including partition functions. A common screen subtracts optical depth k. A rival isotherm has form a−bEᵢ−h(λᵢ), with b>0. Work on a finite set of at least three distinct energies. For known extinction, set h=k. Otherwise minimize the largest absolute difference across lines over the allowable pair (k,h), a and b, taking an infimum where necessary. This is a distance between model sets. Errors bounded in magnitude by ε on each side cannot produce coincident reports if the distance exceeds 2ε.

At a fixed candidate h the observed corrected log values zᵢ (after adding h) give an exact temperature test. Intersect b>0 with all intervals

    [(zᵢ−zⱼ−2ε)/(Eⱼ−Eᵢ), (zᵢ−zⱼ+2ε)/(Eⱼ−Eᵢ)]     for Eᵢ<Eⱼ .

Equal-energy differences must be ≤2ε in absolute value. For any surviving b the intervals zᵢ+bEᵢ±ε intersect pairwise and hence globally, providing the intercept. Reciprocals give feasible temperatures. For two distinct energies with consistent duplicates a noiseless mixture always fits the decreasing chord, already making the test ambiguous without any foreground.

## 2. An exact criterion

Let L and H denote the lowest and highest energies and C the chord joining their values of F. Since F′ is the negative weighted mean inverse temperature and F″ its weighted variance, F is decreasing and convex. Define

    D = ½ max_E [C(E)−F(E)] .

The line C−D is an admissible isotherm and attains error D. Its residual is +D at L,H and −D at any maximizer M of the chord gap. No affine adjustment can be strictly positive at both endpoints and negative at M, proving optimality for D>0. D=0 is immediate.

Call the sampled difference s=k−h admissible if its consecutive nonzero increments in wavelength order change sign at most r times. Consider the broad envelope of all pairs of decreasing, nonnegative screens obeying that restriction. It permits any such s on the sampled wavelengths. Interpolate s piecewise linearly and add a positive, sufficiently steep descending baseline to both s and zero on the finite band. Their difference is unchanged.

**Theorem.** The envelope distance equals D for every finite thermal mixture exactly when, for every interior M and each A in {L,H}, the wavelength-ordered labels restricted to A,M contain at least r+3 alternating entries as a subsequence. Equivalently, count runs after removing all other levels.

**Sufficiency.** Assume D>0 and choose any deepest M. An improvement would require an adjustment g(E)+s(λ) to C−D, with g affine, strictly positive in total at all endpoints and strictly negative at all observations of M. Choose the endpoint A with g(A)≤g(M). Every s-value at A would have to exceed every s-value at M. Alternating r+3 such labels requires at least r+1 changes of increment sign, impossible. Equivalently, for each endpoint one can choose an observation there whose s is ≤ some value at M. Combine those two endpoint observations with the chord weights giving energy M, and compare to the highest s at M. This cancels the affine part and retains at least 2D of signed residual difference. Tied deepest levels therefore pose no problem.

**Necessity for the envelope.** Suppose some A,M have at most r+2 runs. Pick the other endpoint B. Choose affine g with g(A)=−1/2 and g(M)=0, giving g(B)>0. Set s to 1 at A and −η at M for 0<η<g(B). Interpolate monotonically between successive specified values and extend flat at the ends. This has at most r turns. The required adjustment signs now hold for A, B and M regardless of where B occurs.

To make M the only interior level at maximum error, take two components with

    F_t(E)=log[exp(−t(E−M))+exp(−2t(E−M))] .

After division by t the limit is the larger of two lines intersecting at M, with uniform discrepancy ≤log(2)/t. The limiting chord gap has a unique peak at M. On a finite grid this remains true for sufficiently large finite t. All other interior levels have strictly positive slack, so a sufficiently small positive multiple of g+s improves the fit everywhere that was tight, preserves negative slope and stays within the slack. This proves strict loss for some physical positive temperatures under an admissible screen pair.

For k=τ(λ/2.2 μm)^(−p), τ≥0, p>0, the derivative of a difference of two screens has at most one zero unless identically zero, by dividing out one power. Thus r=1 suffices even with different exponents. The constructed converse screens can have more freedom than this family. A failed alternation alone cannot establish ambiguity under power laws. More generally, if the screen difference is within uniform error η of an admissible sequence, the triangle inequality lowers the guaranteed distance by at most η.

For r=1 every level needs at least two lines. For survival of an arbitrary single deletion while keeping every level and preserving the criterion, each needs at least three. This is sharp as an order statement. Repeat a full ordering of the energy labels three times. Each two-label restriction has six alternating entries, leaving at least four runs after deletion.

## 3. Tests

The [initial protocol](protocol.md) preceded the enumerations. The [follow-up](robustness-plan.md) followed knowledge of the failed practical test and an O-branch line just above the cutoff. It uses the same catalog and simulated emission. The [independent reviewer](review.md) derived the criterion from the registration and enumerated the extracted line table before receiving the investigator’s conclusions. The investigator saw the reviewer’s primary counts before finishing the primary panel code. Both shared the catalog extraction.

**Order tests.** For a chosen pattern of monotonicity directions along wavelength the unknown offset can be absorbed into s. At b≥0 define uᵢ=F(Eᵢ)+bEᵢ. An order-respecting s within error t exists iff uᵢ−uⱼ≤2t whenever the order requires sᵢ≤sⱼ, including transitive comparisons. Indeed set sⱼ to the largest uᵢ−t over its predecessors including itself. The remaining linear program minimizes the maximum of zero and finitely many affine functions of b. Its dual extreme points use a single nonnegative slope or mix two opposite slopes to zero. The scripts evaluate those bounds and minimize over order patterns. Allowing b=0 computes the same infimum by continuity.

All 90 balanced six-letter orders and 2,520 balanced eight-letter orders in the primary test agreed with the theorem to 10⁻⁸. Twelve and 72 respectively passed, requiring both registered mixtures in the four-energy comparison. For nine letters, three per level, all 1,680 orders agreed for each r=0,1,2,3. Counts preserving D were 1,386, 870, 190 and 24.

**Line selection.** From [Roueff et al.](https://arxiv.org/abs/1909.11585) we used 37 transitions of H₂ with vᵤ=1,2,3, Δv=1, odd Jᵤ through 9 and ΔJ=0,±2 between 1.5 and 4.8 μm. We selected two lines each from three energies, requiring fractional pair gaps ≥0.001. Energy fluxes were proportional to

    gᵢ Aᵢ / λᵢ × [exp((11000−Eᵢ)/1200)+exp((11000−Eᵢ)/3000)] × exp(−kᵢ).

The foreground for selecting bright lines used τ=1, p=1.8. Fluxes were normalized to the brightest of all 37. This brightness selection is conditional on the chosen mixture and screen. The mathematical contrast holds separately for the selected panel. We used no measured source fluxes.

## 4. Results

**The primary design failed.** At a 1% line floor, no protected panel through 2.8 μm exceeded 0.10 in uniform log distance. The best uses 1–0 S(1), Q(3), S(7), Q(9) and 2–1 S(1), Q(3). The middle and high energies are only 267.3 K apart, limiting curvature leverage despite the correct ordering. Allowing fluxes down to 0.1% or extending to 4.8 μm recovered strong contrasts.

|Temperatures (K)|τ, p|Band end (μm)|Floor|Eligible|Protected|Protected D>0.10|Best protected D|
|---|---|---:|---:|---:|---:|---:|---:|
|1200,3000|1,1.8|2.8|1%|35|5|0|0.0211|
|1200,3000|1,1.8|2.8|0.1%|120|31|8|0.3397|
|1200,3000|1,1.8|4.8|1%|724|196|89|0.2914|
|1200,3000|1,1.8|4.8|5%|24|6|0|0.0446|
|1200,3000|2,2.2|4.8|1%|586|148|56|0.1971|
|1600,2400|1,1.8|4.8|1%|724|196|0|0.0592|

Removing any one line from the primary winner reduced the broad-envelope distance to zero. On the narrower control grid with both exponents independently 1.2 to 2.6 by 0.2 and both τ in [0,3], the six minimized distances ranged from 0.00130 to 0.02110. Seven of eight one-line-per-level choices reached numerical zero on this grid. For example [IDs 3,12,16](controls.csv), the S branches alone, match an isotherm with b≈0.000647796 K⁻¹ using p=1.2, τ≈0.127588 for the mixture and zero rival attenuation. For this triple the three linear interpolation equations in intercept, b and τ have a nonsingular matrix and positive b and τ. The displayed parameters are rounded. A 1500 K self-comparison yielded error below 10⁻¹⁵.

![Observed wavelength order and simulated design counts](figure.png)

**Figure 1.** A shows the catalog wavelengths for the leading six-line panels. Matching colors connect lines with the same upper level within each panel. The dotted line at 2.8 μm nearly overlaps the 2.802516 μm transition. B shows the subsequent two- or three-lines-per-level search for r=1 with the 1% floor. The stricter screen checks other H₂ lines in the same simulated source.

**Follow-up.** At R=1000 the first successful upper wavelength was 2.802516418 μm using only selected-line separation, meeting the 2.81 prediction. This panel uses 1–0 Q(1), O(3), S(5), Q(7) and 2–1 S(5), Q(7). We then required separation from every other transition among 4,712 catalog entries with predicted flux at least 0.1% of the original reference under the same thermal model, including even J. We required a gap of one nominal resolution element, reducing gaps and increasing pair means by the reported wavelength uncertainty bounds. The nearest qualifying neighbor to 1–0 O(3) was 2–1 Q(11) at 2.803817777 μm. The conservative fractional gap 0.000464 failed at R=1000 and passed at 2700. With isolation, the minimum successful upper wavelength shifted to 3.234987632 μm at 1000 and returned to 2.802516418 μm at 2700. At R=100 no isolated qualifying panel survived.

Requiring protection against two turns at R=1000 raised these cutoffs to 3.8074 μm without catalog isolation and 4.5755 μm with isolation. No design survived arbitrary loss of one line at 1% even through 4.8 μm. At 0.1% two survived with selected-line separation and one with isolation.

## 5. Interpretation and limitations

The theorem separates protecting a contrast from making it large enough to matter. Curvature depends on population weights, temperature ratio and energy placement. The theorem does not certify a unique thermal distribution. Fluorescence, density effects, optical depth, spatially distinct screens or a calibration error can also bend an excitation diagram. A common power law may be inadequate near absorption features or across a wide infrared band. [Line strength errors](https://arxiv.org/abs/2308.10085) and relative calibration consume the same log-error budget as flux noise.

The follow-up uses resolving powers suggested by [NIRSpec modes](https://jwst-docs.stsci.edu/jwst-near-infrared-spectrograph/nirspec-instrumentation/nirspec-dispersers-and-filters). It omits line profiles, velocities, other species, spectral gaps, throughput and cross-setting calibration. One resolution element is a design proxy. Actual isolation, foreground shape and sensitivity require independent observations. The finite enumerations are existence tests with no statistical sampling or population inference. Their overlapping line choices do not constitute independent replications.

[Source and search record](sources.md) · [Scripts and data](README.md) · [Review](review.md)
