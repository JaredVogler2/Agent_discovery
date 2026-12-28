# Another wavelength or a reference? Sharp stress ambiguity under uncertain photoelastic dispersion

*Model study · 28 December 2026 · manuscript for technical review*

## Abstract

Three signed retardance phases may leave large ambiguities in a uniform stress difference when the stress-optic response is only approximately known. We derive an exact reduction to three real variables and integer fringe differences. For synthetic coefficients with ±3% scale uncertainty and an uncertain inverse-square term, we compare one more unknown-load color with a known-load reading. At 0.0025 cycles bounded error, the fourth color reduces worst-case ambiguity to 4.692 MPa versus 6.815 MPa for the reference with a close triad. With a spread triad, the reference leaves 0.067 MPa versus 4.692 MPa for the fourth color. Both rankings reverse at 0.010 cycles. We prove a sharp error threshold at which even continuous wavelength coverage admits an entire fringe of ambiguity. One predicted threshold bracket failed. These results depend on the uncertainty model and require validation with characterized optics.

## Question

[Three-wavelength digital photoelasticity](https://doi.org/10.1364/ao.480155) and [fringe combination matching](https://doi.org/10.1046/j.1475-1305.2003.00073.x) motivate using multiple colors to establish total fringe order. Wavelength choice itself is a studied problem in [interferometry](https://doi.org/10.1117/12.929874) and [multiple-frequency ranging](https://arxiv.org/abs/1604.08845). [Glass stress-optic dispersion](https://doi.org/10.1088/0022-3727/5/12/317) adds a nuisance parameter that can compensate changes of stress across wavelengths. We ask when one additional scalar reading should measure a different wavelength or characterize the coefficient at a reference load. This question concerns informational limits after phase retrieval. See the [prior-work screen](sources.md) for related methods and gaps.

## Model and design

A uniform known-axis specimen has a nonnegative principal stress difference s between 0 and S=80 MPa. With wavelength w in nm, pivot P=589.3 nm and x=(P/w)²−1, the ideal signed phase in cycles is

    F = c s (a+b x)/w,    c=90,   |a−1|≤ρ=.03,    |b|≤β=.025.

The factor combines a 30 mm path with nominal coefficient 3 nm/(mm MPa). [SCHOTT TIE-27, §2.2](https://media.schott.com/api/public/content/d33171e170af4b94a8e49b11d758258e?v=d789e9b4&download=true) gives the path law, an anchor at P and a measurement accuracy of ±3% or ±0.06×10⁻⁶ mm²/N. We use this to set a benchmark scale. The box of coefficients, one-term dispersion, stress range and circular error budgets are hypothetical. In particular the two extreme slopes need not occur in a given glass.

The device reports each phase modulo one within ε cycles. Two worlds fit a shared possible reading precisely when their phase difference lies within t=2ε of an integer. This follows by intersecting two circular error intervals, choosing their common midpoint along the shorter arc. Errors can vary freely within their bounds. The ambiguity is the largest stress gap D between worlds fitting some common set of reports. Any point estimator can then be wrong by at least D/2. Taking the midpoint of the lowest and highest feasible stresses per report attains this worst-case error.

The [primary plan](protocol.md) fixes close (575,P,605) and spread (450,P,650) triads and ε=.0025. Add either one unknown-stress phase at 405 to 700 nm in steps of 5 nm, skipping repeats, or one pivot reading at a known reference stress R=10,20,…,80 MPa with the same path and coefficients as the specimen within each world. Evaluate 58 colors and eight loads per triad. A smaller minimum diameter by at least 1 MPa for color with close wavelengths and reference with spread wavelengths is required. Repeat at ε=.001,.005,.010. Comparisons optimize the exact finite grid, with no statistical inference or sampling.

## Exact projection

Write s₂≥s₁, D=s₂−s₁, u=s₂a₂−s₁a₁, v=s₂b₂−s₁b₁. At a pivot reference the maximum phase difference 2ρcR/P is below 1−t throughout the grid. Thus its only compatible integer difference is zero and |a₂−a₁|≤r=min(2ρ,tP/(cR)). Without a reference r=2ρ.

**Proposition 1.** Every possible (D,u,v) can be realized with s₂=S. For 0≤D≤S the exact domain is

    |u−D| ≤ ρD+(S−D)r,    |v| ≤ (2S−D)β.

Indeed u=D a₂+(s₂−D)(a₂−a₁). Both bounds increase weakly with s₂. At S set z=(u−D)/(ρD+(S−D)r), choosing zero for zero denominator. Use a₂=1+ρz, a₁=1+(ρ−r)z, b₂=−b₁=v/(2S−D). These choices satisfy all bounds and realize both coordinates simultaneously.

For each color impose |c(u+v x)/w−k|≤t. Enumerate pivot integers by −Sr≤u≤S(1+ρ), then bound other integers using the pivot interval and |v|≤2Sβ. For each tuple eliminate v then u by pairing upper and lower bounds. The resulting rational interval in D gives both endpoints or infeasibility. Back-substitute and verify an original two-world witness at every maximum. This also handles fixed-coefficient controls. An [independent implementation](independent.py) solving a mixed integer model checked every primary maximum and its zero-order counterpart. Both calculations rely on the same endpoint reduction. The largest absolute discrepancy was below 5×10⁻¹¹ MPa after rounding independent output, against 10⁻⁶ allowed.

## Finite results

All entries are diameters in MPa. Parentheses count tied best colors. R=80 was uniquely best among tested references in each row.

| Triad | ε | Base | Best fourth color | Best reference |
|---|---:|---:|---:|---:|
| Close | .001 | 11.0300 | 4.6729 (42) | 6.7761 |
| Close | **.0025** | 11.0490 | **4.6920 (23)** | 6.8149 |
| Close | .005 | 11.0808 | 4.7238 (3) | 6.8795 |
| Close | .010 | 11.1444 | 11.0836 (1) | **7.0085** |
| Spread | .001 | 4.6729 | 4.6729 (58) | 0.0270 |
| Spread | **.0025** | 4.6920 | 4.6920 (58) | **0.0675** |
| Spread | .005 | 4.7238 | 4.7238 (58) | 0.1349 |
| Spread | .010 | 11.1444 | **4.7873 (32)** | 7.0085 |

The primary margins were 2.123 and 4.625 MPa. Close-triad winning colors were all grid points from 405 through 495 and 685 through 700. The [801 feasible branch records](branches.csv) across 560 cases comprise 560 all-zero and 241 all-one order vectors. No mixed orders survived. For instance the primary close triad admits stresses 80 and about 68.951 MPa with a₂=.97, a₁=1.03 and b₂=−b₁≈−.023. Their phases differ by almost a full cycle at every color. The primary spread triad has only zero order, leaving little benefit to further sampling of the unknown.

| Primary control | Close | Spread |
|---|---:|---:|
| Known coefficients | 0.03194 | 0.02500 |
| Only scale uncertain | 4.69121 | 4.68447 |
| Only dispersion uncertain | 6.58052 | 0.03274 |

Dispersion alone can create the close alias. Scale alone already leaves a several-MPa ambiguity. Even without measurement error, a₂=1−ρ, a₁=1+ρ, b₂=b₁=0 and D=2ρS/(1+ρ) make all unknown-load readings identical at every wavelength. This gives a 4.660 MPa floor.

![Ambiguity under alternate readings and optimal one-fringe error over a continuum](figure.png)

**Figure 1.** Left and center show distinct error settings with the primary setting shaded. Lines guide the eye. Right shows the best uniform approximation to one fringe across 450–650 nm, plotting half the signed phase discrepancy from one. Its interior extreme is near 529 nm. The dashed line marks the pivot.

## Continuous-band follow-up

The high-error reversal motivated a [separately registered extension](band-plan.md). It uses the same model and provides a mathematical check, with no independent physical data.

**Proposition 2.** With both uncertainties and pivot present, every registered design has the same zero-order diameter for given reference and ε, even after adding all colors in [405,700]. Put U=tP/c. Then

    D₀ = (U+Sr)/(1−ρ+r).

The pivot forces u≤U. Combining this with Proposition 1 gives the upper bound. Take u=U and v=−U/2. Since −1<x<2 throughout, the tangent inequality 0<1−x/2≤(1+x)^(−1/2) places the phase inside the required interval at every wavelength. The choices D=D₀≤S and |v|≤(2S−D₀)β are feasible in all registered cases. Exact values matched [536 zero-order checks](band.txt). Hence whenever a color choice attains D₀, no further unknown-load wavelengths in this band can improve it under these assumptions.

**Proposition 3.** Suppose all wavelengths of a connected interval [L,H] are observed with ε<1/4. The phase difference g(w)=A/w+B/w³, where A=c(u−v) and B=cvP², must stay near a single integer by continuity. Define

    z=L⁻²+1/(LH)+H⁻²,    m=√(3/z),    p(w)=1/w−1/(z w³).
    ε*=(p(m)−p(L))/(2(p(m)+p(L))).

No nonzero order is possible for ε<ε*. At equality, order one is possible for each band below, including with a known scale a=1.

To see this, p(L)=p(H)>0 and differentiation gives the unique interior maximum at m. Set A=2/(p(m)+p(L)), B=−A/z. Then g−1 alternates between −2ε*, +2ε*, −2ε* at L,m,H. Any strictly better approximant would differ from this one by a function with two sign changes, impossible because multiplication by w³ gives a linear function of w². For any other nonzero integer k divide by k, so the required error is at least |k|ε*. Finally take v=B/(cP²) and D=u=A/c+v. Setting both scales to one gives identical reference signals for any R. The remaining conditions are 0<D<S and |b₂|=|b₁|=|v|/(2S−D)≤β with opposite signs. Rational enclosures for m by integer square root and monotone endpoint evaluation establish feasibility.

| Band (nm) | m (nm) | ε* (cycles) | D (MPa) | Required slope magnitude |
|---|---:|---:|---:|---:|
| 575–605 | 589.555 | 0.00024243 | 6.5510 | .02137 |
| 450–650 | 528.912 | 0.01251117 | 6.6095 | .01582 |
| 405–700 | 507.133 | 0.02726263 | 6.7128 | .01435 |

The spread-band prediction (.005,.010] **failed**. At .010 the spread triad admits a full-fringe alias whereas its continuous band excludes one. The same alternation argument requires only three samples L,m,H for a common integer. The 530 nm grid addition indeed attained the zero-order floor in that case. Three arbitrary samples may admit other order vectors. With close colors every tested ε exceeds the continuous-band threshold. A pivot reference alone cannot rule out this witness.

## Scope and next test

The ranking concerns one additional phase and a worst-case loss. Costs, reference-loading uncertainty, instrument bias, finite bandwidth, errors shared over colors, raw intensity sign ambiguity and spatially varying axes could change it. In particular a known sign of dispersion, a calibrated slope or a tighter stress range may exclude the adversarial pair. Conversely an unmodeled higher dispersion term can enlarge the set of possible phase histories. Reported diameters have no frequency interpretation. The continuous-band result presumes arbitrary bounded errors even across a dense spectrum.

A decisive external test would measure the joint scale and dispersion range for a specified material family under independently characterized stress and temperature, establish phase error bounds on a separate optical standard and recompute admissible pairs before testing held-out load histories. If that range excludes the symmetric slopes needed here, the illustrative numerical thresholds do not transfer. Experimental validation and a fuller prior-art comparison would be appropriate before considering *Applied Optics* or *Optics and Lasers in Engineering*. This work describes an information limit and a design comparison. No new instrument or patent claim is proposed.

All input choices, branch endpoints, witnesses and verification commands are [archived here](README.md). The numerical work and draft are AI-generated. Authorship and external review remain open.
