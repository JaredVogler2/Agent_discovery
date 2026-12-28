# A repeated diffraction order bounds a directional strain contrast under instrument drift

*Methods note for mathematical review. Potential venue after assessing measurement assumptions and prior art: Journal of Applied Crystallography.*

## Abstract

Two calibrated standards can leave the sign of a strain-variance contrast unidentified, even with exact peak shapes. In a reciprocal-space convolution model we show how repeating one reflection family bounds that contrast. At normalized scattering-vector magnitudes 2, 3 and 4, for families A, B and A, respectively, an adjacent instrument variance change of at most L gives a sharp worst-case error radius L/9. Matching entire observed profiles attain the bound. A low-frequency Fourier certificate with known support recovered all 252 moment-certified signs in a factorial panel of 441 synthetic cases. The predicted exact collision of integral breadths with opposite certified signs failed in that panel. A subsequent construction gives continuous, symmetric, unimodal peaks with exactly equal breadths and opposite signs. The conclusions depend on finite moments, a common size contribution and the assumed variation bound. No measured strain data were tested.

## Model

[Variance, breadth and Fourier analysis were previously compared experimentally](https://doi.org/10.1154/S037603080000344X). [Integral-breadth limitations](https://doi.org/10.1107/S0021889804004583) and [anisotropic broadening](https://doi.org/10.1016/j.matchar.2018.05.018) have also been studied. Here we ask when different strain rankings can give *identical* observations.

Work on one reciprocal-space displacement axis in synthetic units. Scattering-vector magnitude q is normalized. A bound stated in q should not be transferred unchanged to equal steps in diffraction angle. All profiles are centered probability laws with finite variance. Let Dᵩ multiply displacements by q and let * denote independent convolution. Write

    M₂ = S * K₂ * D₂(A)
    M₃ = S * K₃ * D₃(B)
    M₄ = S * K₄ * D₄(A).

S represents the same size contribution at every peak, A and B represent strain in two families, and K is the instrument kernel at each position. The strain variance contrast Δ = Var(B) − Var(A) has the same sign as the RMS contrast. Calibration standards reveal K₁ and K₅ exactly. Assume adjacent instrument variances differ by at most L. The standards do not establish this bound between their positions.

## Sharp identification result

**Without q = 4.** Let J be the sum of four fair independent ±1/2 steps, with variance one. A superscript denotes repeated independent convolution. Use Kᵢ = J² throughout and the following alternatives.

| World | S | A | B | Δ |
|---|---|---|---|---:|
| 0 | D₆(J) | Point mass at zero | J² | +2 |
| 1 | Point mass at zero | D₃(J) | J² * D₂(J) | −3 |

At q=2 the additional factor is D₆(J) in either case. At q=3 both include D₃(J²) and D₆(J). All measured profiles and standards therefore coincide before q=4. Scaling the specimen components by any positive constant preserves equality and scales both contrasts quadratically. The additional peak moves the D₆ factor in world 1 to D₁₂, separating the alternatives. This is a synthetic withheld reflection, not out-of-sample field validation.

**With q = 4.** Put vᵢ = Var(Mᵢ) and kᵢ = Var(Kᵢ). Use

    Z = (12v₃ − 7v₂ − 5v₄) / 108
      = Δ + [7(k₃−k₂) + 5(k₃−k₄)] / 108.

This follows from variance addition and 7·4 + 5·16 = 12·9. Consequently |Z−Δ| ≤ L/9. If the interval excludes zero the sign follows. The rule itself does not use the endpoint standards. Those standards may constrain individual cases, but cannot generally improve the worst-case radius.

**Tightness with entire profiles.** For L = 1 put S at zero, A = D₁/₃(J), K₁ = K₂ = K₄ = K₅ = J². In one world set B at zero and K₃ = J³. In the other use B = D₁/₃(J²) and K₃ = J. The q=3 observation is J³ in both. No other observed profile changes. Δ takes values −1/9 and +1/9, forcing any estimator to err by at least 1/9 in one world. Even the stronger neighboring-kernel condition holds, since each change adds or removes one independent J factor. Scaling all displacements by √L proves sharpness for positive L over the model class. At L = 0 the identity is exact. This is a uniform worst-case result, without a claim of sharpness at each fixed pair of standards.

Allowing the size variances to change by up to R per adjacent position enlarges the guaranteed radius to (L+R)/9 by the triangle inequality. If size is completely unrestricted by family, a B-only size contribution at q=3 can absorb a B strain component. The repeated A order alone then cannot isolate the contrast.

## Low-frequency diagnostic

With known complete support diameter W and characteristic function φ, define D = (1−|φ(t)|²)/t². For independent copies X,Y the numerator equals E[1−cos(t(X−Y))]. Bounding 1−cos z between z²/2−z⁴/24 and z²/2 and using |X−Y| ≤ W gives

    (1−t²W²/12) Var(X) ≤ D ≤ Var(X).

Use the resulting two-sided interval when its left coefficient is positive. Propagate endpoints through Z with the correct signs and expand by L/9. The point comparison uses −log |φ(t)/φ_standard(t)|² divided by t². The common standard term cancels in Z. The rigorous interval instead uses the modulus and W. Detector noise can dominate 1−|φ|² at low frequency, and ignoring unresolved tails would invalidate W.

## Registered tests

The [primary plan](protocol.md) crossed three size laws, three central instrument responses and seven strain laws per family. The complete [synthetic profiles](profiles.csv.gz) are rational lattice masses. Integral breadth uses area divided by maximal intensity on a common grid. Squared breadth divided by 2π supplies a Gaussian proxy only. All 189 ties remained unresolved by the moment and Fourier certificates. The exact-moment calls covered all 252 unequal cases. At L=1, the 1/64 and 1/32 frequencies each recovered 252 of 252, exceeding the 80% primary gate. At 1/16 the count fell to 224. No false interval sign occurred. The independent rational Taylor audit matched 2,670 model-frequency rows, including the special examples and the larger bound. See [comparison](compare.txt).

| Factorial group | Cases | Moment calls | 1/64 | 1/32 | 1/16 |
|---|---:|---:|---:|---:|---:|
| Symmetric | 216 | 132 | 132 | 132 | 114 |
| Includes asymmetric H | 225 | 120 | 120 | 120 | 110 |
| All, L=2 or L=1 and R=1 | 441 | 252 | 252 | 252 | 220 |

The breadth proxy ranked 49 of the 252 unequal cases incorrectly and broke 182 of 189 ties. The unguarded-in-model log diagnostic ranked every unequal case correctly but broke 186 ties at each frequency using a numerical zero tolerance of 10⁻⁹. Neither should be read as a certificate. No two factorial cases had the same three breadths and opposing certified contrasts. **The factorial collision prediction failed.** The separate two-order example did exhibit such a collision, but its discrete profiles include separated components.

## Continuous counterexample following the failed prediction

The [extension](breadth-plan.md) was specified after those results. Take a constant instrument response formed from centered unit-spacing discrete uniforms of lengths 2, 3 and 4, convolved together, then convolved with a continuous uniform on [−1/2,1/2] and a symmetric triangular kernel on [−1/4,1/4]. S is concentrated at zero. Let P be uniform on the integers −2,…,2. Let Q have mass 1/5 at −1,0,1 and 1/10 at each of ±2 and ±3. Use (A,B) = (P,Q) or (Q,P).

For each q = 2,3,4, convolving the dilated strain law with the length-q discrete uniform first fills each lattice block of length q with constant mass. The sequence is symmetric and nonincreasing away from zero. Additional symmetric uniform convolutions preserve this property, as can be seen by writing any such sequence as a nonnegative sum of centered interval indicators and counting overlaps. The full discrete kernel has integer positions from −3 to 3. The continuous unit uniform fills the bins, and triangular smoothing preserves symmetry and monotonicity by the same centered-interval argument. The resulting densities are continuous, with a possibly flat maximum.

P and Q agree at 0 and ±1. Their other masses occur after dilation at distances at least 4. They cannot affect the center, since the complete instrument support is within ±3.75. Therefore both worlds have identical peak heights and unit areas at every position. The breadths from q=1 through 5 are **4, 10, 15, 20, 4**. Yet Var(P) = 2 and Var(Q) = 3 imply opposite unit contrasts. At t=1/64 the two expanded Fourier intervals are approximately [0.863,1.150] and [−1.157,−0.862]. See [extension output](breadth.txt).

![Continuous profiles for opposite strain rankings with identical breadths](figure.png)

*Figure 1. The two solid and dashed profiles in each panel have equal areas and heights. Differences in their shoulders and tails retain information lost by the breadth.*

## Scope

These are exact or high-precision tests of a specified model. The panel contains few near-ties and supplies no estimate of performance on physical samples. Real profiles can have long tails, overlapping reflections, orientation-dependent size or correlations that violate convolution independence. [Halder and Wagner](https://doi.org/10.1154/S037603080000344X) already documented sensitivity to the integration range. A practical validation would need independent calibration between the standards, measured backgrounds and tail bounds, and a comparison against other orders with known directional broadening. Until then the result concerns conditional identifiability.
