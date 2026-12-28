# Which GNSS stations separate a fault step from equipment jumps? A strain-dependent ranking reversal near Parkfield

Methods note for evaluation at *Journal of Geodesy*. Authorship and submission undecided. Observed coordinates, synthetic signals.

## Abstract

We compared two eight-station layouts using public GNSS coordinates near Parkfield, California. One layout favored high modeled displacement. The other replaced half of those stations with distant references. We allowed each of two competing explanations one arbitrary station jump and bounded horizontal errors. Against a rigid planar frame the high-displacement layout distinguished a modeled buried strike-slip step above 21.8 mm of slip, compared with 40.9 mm for the distributed layout. Allowing a free affine background reversed the comparison to 216.7 versus 42.2 mm. For componentwise bounds on the symmetric part of the background gradient, numerical enclosures place every transition between the layouts in 0.41939–0.41986 mm/km. The reversal persisted for 40 and 80 km rectangular sources but disappeared at 20 km. These are conditional design comparisons with stipulated error bounds, without measured coseismic steps or frequency-based detection claims.

## Question and scope

GPS robustness depends on network configuration [1], and the Parkfield network has already served as an example of limited slip resolution [2]. Temporal offset detection [3] addresses a different uncertainty from the spatial ambiguity of a step at a known epoch. We ask whether the sets of possible before-to-after displacement vectors for two explanations overlap. If overlap occurs, even a perfect classifier must fail on some allowed inputs. Disjointness is conditional on the two specified models.

A large signal helps against translation. Across a narrow band of distances on either side of a fault, an approximately linear deformation can reproduce much of the same pattern. Distant stations can help by observing whether the displacement decays. They can also consume limited station slots where local signal is weak. We [registered](protocol.md) a single prediction before selecting coordinates, commit 3a6930c. The layout favoring high displacement would require less slip under rigid nuisance and more under unrestricted affine nuisance.

## Construction

We used [Nevada Geodetic Laboratory station metadata](sources.md) [4]. Record endpoints had to span 2020-01-01 through 2023-01-01 with at least 1,000 solutions. These criteria do not guarantee continuous availability. Project degrees near 35.90° N, 120.43° W onto local east and north coordinates E,N with spherical radius 6371 km and longitude scale at center latitude. Set θ=320° clockwise from north, p=(sin θ,cos θ) and n=(cos θ,−sin θ). The coordinates x and y are projections onto the normal n and strike p respectively. Exclude x=0. Use |x|,|y|≤50 km. Keep sites at least 1 km apart by descending solution count then station code. The first window sufficed, with 56 retained sites.

Our synthetic along-strike invariant step in millimeters is S times

    f(x) = p [atan(x/2) − atan(x/12)] / π,

with x in km. This represents a vertical strike-slip interval at depths 2 to 12 km in the long-rectangle limit [5]. The absolute amplitude peaks at |x|=√24 km, by differentiation. This is an idealization of a buried source near Parkfield. The geometry and slip are hypothetical and no 2004 event reconstruction is attempted.

Each design has four sites per side. **Peak** takes the four largest modeled amplitudes per side. **Spread** takes the largest two and the two most distant remaining sites by |x| with |x|≥20 km. **Near** takes the four closest to the center per side. Sites stay fixed for all stress tests.

## Separation with bounded errors

In each explanation each station can have an unknown horizontal step error in the ellipse with east and north semiaxes 2 and 3 mm. Let W=diag(1/2,1/3) whiten it to a unit disk. A station jump is an unconstrained two-component displacement. Allow up to k such sites separately under the fault and no-fault explanations. Nuisance displacement Bᵢβ includes a translation and optionally an infinitesimal rotation times (−N,E), a similarity scale times (E,N), or a free symmetric gradient in addition to rotation. The affine version represents local deformation beyond a rigid frame change.

For the unbounded linear nuisance families define

    D = min over deletions |J|=2k and β of max over i outside J of ‖W(fᵢ − Bᵢβ)‖₂.

The two explanations overlap exactly for S D ≤ 2 when S≥0. Indeed, outside the union of jump sites the difference of the two error disks is the disk of radius two. The difference of the two frame fields belongs to the same linear family. Conversely, divide any chosen 2k sites into two groups of k. Put each group's arbitrary discrepancies into the corresponding explanation, and split every other whitened residual equally with opposite signs. Thus the critical slip is 2/D, with infinity for D=0. At equality ambiguity remains. With equipment jumps in only one explanation remove k sites instead. The criterion protects against arbitrary site offsets without assigning their probabilities.

For the noiseless check find the smallest number of sites whose removal gives a consistent linear fit. We enumerated subsets and varied the maximum absolute whitened component tolerance between 10⁻¹¹ and 10⁻⁷, also perturbing positions by deterministic sine and cosine offsets of amplitude 10⁻⁵ km at tolerance 10⁻⁹. This tests numerical support stability.

## Numerical checks

For each retained subset we minimized the maximum absolute projection of whitened residuals on 32 equally spaced unoriented axes by linear programming. The largest angular miss is π/64, so the optimized polygon norm lower-bounds the Euclidean optimum and multiplying by sec(π/64) upper-bounds it. A direct Euclidean evaluation at the solution gives an upper witness. For the lower estimate we combined signed LP multipliers into station vectors q, removed their projection onto the free design columns, and normalized the sum of their lengths to one. A dual contrast annihilating the free columns cannot exceed the maximum error. For bounded columns subtract the cap times the summed absolute contrast on those columns.

For residual numerical failure of annihilation we also subtract its norm times an upper bound on the free coefficient norm. For n retained sites, maximum whitened input norm R, bounded column matrix H with b coefficients of cap c, and least singular value σ of the full-rank free design, that bound is (2√n R + ‖H‖F √b c)/σ. The zero fit gives maximum error ≤R, hence the bound follows by the triangle inequality. We used solver tolerances 10⁻⁹, checked polygon consistency to 2×10⁻⁸, and padded bounds by 10⁻⁹. Floating-point rounding remains a limitation. [Independent review](review.md) used enclosing circles for rigid motion and affine contrasts on four sites for the parallel infinite-source signals.

## Results

For k=1 the primary prediction passed with separated numerical brackets. Lower critical slips indicate easier separation. Values below are in mm of fault slip, rounded outwards to 0.01 mm.

| Design | Translation | Rigid | Similarity | Affine |
|---|---:|---:|---:|---:|
| Peak | 19.37–19.41 | 21.78–21.81 | 24.73–24.76 | 216.47–216.74 |
| Spread | 30.73–30.78 | 40.88–40.92 | 40.90–40.95 | 42.17–42.23 |
| Near | 32.06–32.11 | 38.30–38.33 | 61.40–61.47 | 239.12–239.41 |

The independent rigid and affine estimates for Peak were 21.792 and 216.705, and for Spread 40.911 and 42.222. Allowing isotropic scale alone retained Peak's advantage. All nine one-factor changes retained the reversal between rigid and affine. The [sensitivity table](thresholds.csv) covers a 2 mm circle, axes rotated 45°, strike changes ±5°, fault-normal shifts ±2 km, depths (1,8) and (4,16) km, and spherical azimuthal equidistant coordinates. No design was reselected. Tests with zero signal and a field generated inside each nuisance family had residuals below 2×10⁻⁸. Using all 56 candidates with translation and no deletions gave about 19.3 mm.

For all three layouts the minimum nonzero residual site counts were 7 for translation, 7 for rigid, 6 for similarity and 5 for affine across the tolerance and perturbation checks. Thus the same noiseless counts conceal very different finite-error behavior. With one deleted site, rigid estimates were near 20.5 mm for Peak and 22.6 for Spread. With four deletions, corresponding to two jumps each, Peak's rigid threshold exceeded 8,300 mm while Spread's was below 139 mm. Four deletions can remove one entire side, leaving a nearly constant signal in Peak. These extreme slips express poor numerical discrimination under the model, without extrapolating source physics.

![Station geometry and bounded gradient sensitivity](figure.svg)

*Figure 1.* Left, selected stations in the assumed fault coordinates. Symbols may overlap. Right, thresholds at the sampled component caps. The plotted bounds are smaller than the markers. The vertical line marks the numerical bracket for all ordering changes in the long-source experiment.

### How much strain changes the answer?

The initial 40 mm controls favored Peak for difference-gradient caps 0.05 and 0.20 mm/km. We then [registered a follow-up](extension.md) at 54db9ef. Constrain each east-north component of the symmetric part of the difference gradient by c in absolute value, leaving rigid terms free. For fixed c let T(c) be the largest slip permitting overlap. In this model the frame limits are in displacement units, so solve directly for maximum S with maximum whitened residual ≤2. Optimize over all two-site deletions. Use 64 unoriented axes with bound 2 for the outer polygon and 2 cos(π/128) for the inner one. Check inner witnesses directly. Allow 10⁻⁶ mm numerical padding for slip and 10⁻⁷ mm/km for the inverse gradient calculation.

At c=0.20, Peak's upper threshold 32.067 mm is below Spread's rigid lower threshold 40.902 mm. Since T increases weakly with c, Peak wins throughout [0,0.20]. Thereafter Spread lies between 42.214867 and 42.227588 mm using the lower estimate at 0.20 and upper estimate without a cap. Minimizing Peak's required c to reach the former using the outer polygon gives a lower bound on any transition. Minimizing the cap sufficient for a Peak threshold 0.001 mm above Spread's unrestricted upper bound using the inner polygon gives an upper bound. Both use deletion of P283 and PKDB. All ordering changes are confined numerically to **0.41939–0.41986 mm/km**. Each fixed-deletion threshold is continuous here by convexity of its feasible set in slip and cap, finiteness and compactness after bounding free coefficients. Taking the maximum over finitely many deletions preserves continuity. At least one crossing follows. We do not assume uniqueness.

This cap applies to differences between explanations in the chosen coordinate axes. No external calibration of plausible local strain was attempted. If reference error is confined to translation, rotation and scale, the large affine penalty does not describe that uncertainty.

### Finite rupture stress

We used Okada's rectangular half-space field [5] for a centered vertical strike-slip source with Poisson ratio 0.25. For left-positive q=−x, along coordinate ξ and depth z, put R²=ξ²+q²+z² and w=R+z. The horizontal corner terms in strike and left directions are

    F₁ = atan(ξ z / (q R)) + ξ q (1/R − 1/(4w)) / w
    F₂ = q²/(R w) − [ln w + z/w + (q/w)²]/4.

Evaluate F(ξ,12)−F(ξ,2) at ξ=y−L/2 minus its value at ξ=y+L/2 and divide by 2π. Rotate the two components to east and north. Reversing q gave odd strike and even transverse components in the test. At L=10⁷ km the maximum absolute discrepancy from the infinite signal was below 6.1×10⁻¹² per unit slip.

| Length (km) | Peak rigid | Spread rigid | Peak affine | Spread affine |
|---:|---:|---:|---:|---:|
| 20 | 64.90–64.96 | 170.89–170.92 | 140.73–140.88 | 369.01–369.38 |
| 40 | 36.81–36.85 | 50.53–50.58 | 270.08–270.32 | 102.19–102.32 |
| 80 | 24.39–24.42 | 40.61–40.65 | 414.53–415.04 | 42.27–42.33 |

The registered reversal persists at 40 and 80 km. At 20 km Peak wins both comparisons and Near gives the lowest rigid threshold of all three, about 53 mm. The finite field breaks the assumption of constant displacement along strike. The infinite-source crossover bracket cannot be applied directly to short ruptures.

## Limits

The layouts compare specific choices within one coordinate snapshot. Global optimality and simultaneous station availability are unverified. Station selection uses the assumed source. Error ellipses are hypothetical and do not encode observed correlations or time-series noise. No vertical observations, three-dimensional geocentric frame changes, spatially varying slip or uncertain event times were fitted. The strongest implication is conditional. A preference for distant sites in this example depends on the permitted regional gradient and the extent of the source. An operational design study would need measured jump statistics and realistic priors on source and frame uncertainty.

## References

1. Yetkin & Berber. [GPS baseline configuration design based on robustness analysis](https://doi.org/10.2478/v10156-011-0044-5).
2. Ziv, Doin & Grandin. [What can be learned from underdetermined geodetic slip inversions](https://doi.org/10.1093/gji/ggt207).
3. Wu, Yan & Yuan. [L1 regularization for detecting offsets and trend change points in GNSS time series](https://doi.org/10.1007/s10291-018-0756-4).
4. Blewitt, Hammond & Kreemer. [Harnessing the GPS Data Explosion for Interdisciplinary Science](https://doi.org/10.1029/2018EO104623). [Station metadata and attribution](sources.md).
5. Okada. [Surface deformation due to shear and tensile faults in a half-space](https://doi.org/10.1785/BSSA0750041135).
