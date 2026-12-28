# A grazing edge changes what workplane light meters can predict

*Mathematical optics · 28 December 2026 · draft for technical review*

## Abstract

A finite vertical aperture transmits uniform diffuse light through at most m horizontal bands. Any 2m distinct centerline distances suffice to identify the layout by horizontal illuminance, and one fewer can leave a complementary pair indistinguishable. When the sensing plane touches the sill, the sharp worst-case exponent relating layout error to reading error is 1/(4m). Moving a panel strictly below the sill improves this to 1/(2m). The distinction is stronger for fixed-eye vertical illuminance and bright solid angle, whose sharp exponents are respectively 1/(4m) at the sill and 1 below it for either quantity. In two of seven synthetic three-meter geometries, both eye observables reversed their layout rankings with a 35 cm change of eye height and margins above 3% of the full-aperture values. This is a limit on optical inference in a direct-light model.

## Motivation and scope

Workplane monitoring and [daylight glare](https://doi.org/10.1016/j.enbuild.2006.03.017) address different optical quantities. [Roller blind tests](https://doi.org/10.1016/j.solener.2020.11.027) and [scale-model studies](https://doi.org/10.1016/j.buildenv.2016.08.033) motivate asking what can be inferred even from exact readings. We isolate an ideal aperture with neither reflections nor direct sun. Reported lighting is the sum of all transmitted direct contributions. Full glare indices also depend on source detection and positioning, with [sensitivity to processing choices](https://doi.org/10.3390/buildings8080094). We therefore report two linear eye observables and a separate monotone index illustration.

Identifying binary interval layouts is related to the [finite Markov moment problem](https://arxiv.org/abs/0910.5791) and [superresolution](https://doi.org/10.1006/jmaa.1996.0052). Classical [Hobby–Rice bisection](https://doi.org/10.1090/S0002-9939-1965-0178292-5) and [Chebyshev-system unicity](https://arxiv.org/abs/1407.0228) provide starting points. Our question concerns the specific optical kernels, the vanishing response at the sill and how stability for layout differs from that for a smooth eye observable. A [prior-work log](sources.md) records limitations including unavailable full text of Lewis (1996).

## Model

The opening is in a vertical wall. Its height range is [0,H], horizontal coordinate −w≤x≤w, with w,H positive. A layout is the indicator of up to m open intervals in height, each spanning the width. Equalities ignore null sets. Unit luminance is uniform through openings, zero through covered bands. All meters and eyes lie on the perpendicular center plane at positive distance d from the wall. Set

    F(t) = ∫(t+x²)⁻² dx,    −w≤x≤w.

At height −a, a≥0, an upward meter integrates the mask against d(z+a)F(d²+(z+a)²). The two cosines are the wall and detector projections. An eye facing the aperture at height e receives vertical illuminance with kernel d²F(d²+(z−e)²). Its bright solid angle kernel is the width integral of d(d²+(z−e)²+x²)^(−3/2). The latter two are smooth strictly positive functions of height.

For two layouts let δ be the height measure of their symmetric difference, Δ the maximum absolute horizontal reading difference among a fixed finite panel, and D an absolute eye-observable difference. Constants below may depend on geometry, fixed meter positions, observer and m. There is no uniform claim over arbitrarily close distances or as the plane separation tends to zero.

## Identification and sharp stability

Write n=2m. The [primary plan](protocol.md) concerns identification and δ. The [subsequent observer plan](observer-plan.md) concerns D.

**Theorem.** Any n distinct distances on one plane identify the layout. Fewer distances can fail even for complementary layouts. For any fixed panel of at least n distinct distances the following are the largest uniform exponents in δ≤C Δ^α and D≤C′ Δ^β for either eye observable. The last row uses both full panels.

| Horizontal sensors | α for layout | β for fixed eye |
|---|---:|---:|
| a=0 | 1/(4m) | 1/(4m) |
| a>0 | 1/(2m) | 1 |
| Both | 1/(2m) | 1 |

For a>0 the Lipschitz upper bound applies to every fixed height kernel with n−1 continuous derivatives. This does not imply a small constant.

### Proof

**The kernel.** Change variables to y=(z+a)². The meter functionals integrate the transformed binary mask against ψᵢ(y)=(dᵢ/2)F(dᵢ²+y). For any k distinct ordered distances, their evaluation determinant on k strictly increasing y values is positive. Dividing by the Vandermonde in y gives a positive continuous extension to repeated nodes, bounded above and away from zero on the compact height interval.

Here are details of the last assertion. The identity

    F(d²+y)=∫₀^∞ exp(−d²t) exp(−yt) t [∫ exp(−x²t) dx] dt

uses the same finite width. Expanding the determinant and interchanging integrals gives the integral over 0<t₁<…<tₖ of the two determinants of exponentials in dᵢ² and yⱼ, multiplied by positive weights and row factors. Both determinants have the same fixed sign. For fixed distinct t, a nonzero linear combination of k exponentials has at most k−1 zeros counting multiplicity, by factoring out the first exponential, differentiating and applying Rolle's theorem inductively. Thus the determinant stays nonzero even in the confluent evaluation using derivatives divided by factorials. The sign for ordered distinct arguments is constant by continuity. Dividing by the y Vandermonde replaces the evaluation columns by successive divided differences. As nodes merge these converge to the confluent columns up to positive factors from distinct clusters. Polynomial growth in t after differentiation is dominated by exp(−min dᵢ² t) in each integration variable. The divided determinant therefore extends continuously and remains strictly positive by the same integral argument. Compactness yields the bounds.

**Sign changes.** The mask difference g in y takes values 0,±1. Ignoring zero regions, it has k≤n−1 sign changes. In any alternating sequence of sample points each positive point needs a separate interval of the first mask, and similarly for negative points. Choose nodes r₁<…<rₖ separating successive opposite signs, allowing a common boundary. With the first k+1 meter kernels form the determinant with columns at r₁,…,rₖ,y divided by the Vandermonde of the r nodes. Expanding along the last column gives a combination Q of measured kernels with uniformly bounded coefficients by divided differences. Up to orientation its sign agrees with g and

    |Q(y)| ≥ c ∏ |y−rⱼ|.

The empty product gives the k=0 case. For transformed difference length ℓ, remove neighborhoods of radius ℓ/(4k) around the nodes when k>0. At least ℓ/2 of the difference remains, so

    C Δ ≥ |∫ g Q| ≥ c′ ℓ^(k+1) ≥ c″ ℓ^n.

The last inequality uses bounded length. Since ℓ is the integral of 2(z+a) over a set of length δ, it is at least δ²+2aδ. This proves uniqueness and both layout bounds.

**Fewer readings.** For N<n meters the Hobby–Rice theorem gives a ±1 step function annihilating their kernels with at most N cuts. Its positive and negative sets each require at most m intervals. With N distinct distances exactly N cuts are required by the determinant argument. With starting sign prescribed the solution is unique. Two distinct N-cut solutions with the same starting sign would also end with the same sign. Their difference can change sign at most N−1 times since leaving and reentering agreement consumes two cuts and every intervening switch between opposite disagreements consumes two more. Its integral against the N measured kernels cannot vanish. This proves the uniqueness used in the numerical challenge.

**Sharp layout examples.** On [0,h] alternate signs beginning positive at normalized squared-height coordinates

    tⱼ=sin²(jπ/(2n)),   j=1,…,n−1,
    t=((z+a)²−a²)/((h+a)²−a²).

Use the two complementary sets there and close the rest. In t this sign function S annihilates polynomials of degree at most n−2. Indeed t=(1−cos θ)/2 changes it to sign(sin nθ), while a polynomial times the Jacobian becomes a combination of sin(jθ) with 1≤j<n, orthogonal to this square wave. Taylor expansion of each ψᵢ in y then gives Δ=O(((h+a)²−a²)^n). Since δ=h this is sharp for either single plane. For both planes put the same tⱼ in t=z/h and apply Taylor expansion directly to the smooth height kernels, obtaining Δ=O(h^n).

**Fixed observer.** At the sill D≤Cδ by boundedness. For the flush construction with any eye kernel G the signed difference is

    h G(0) ∫₀¹ S(t) dt/(2√t) + O(h²).

The integral is nonzero. Subtract from t^(−1/2) its degree n−2 interpolant at the n−1 cuts. The interpolation remainder has alternating sign aligned with S up to a global sign because the derivative of order n−1 never vanishes on (0,1]. The interpolant integrates to zero against S. As G(0)>0 the exponent is sharp.

For a>0 let J(y)=G(√y−a)/(2√y), smooth through order n−1. With k sign changes interpolate J at the separating r nodes by a combination I of the first k meter kernels. The coefficients are uniformly bounded even when nodes approach one another. To see this, transform the interpolation equations to divided differences in their nodes. The right side stays bounded by derivative bounds, and the transformed matrix has bounded entries and determinant bounded away from zero by the kernel result. Thus J−I has uniformly bounded kth derivative and k specified zeros. The ordinary polynomial interpolation remainder bound gives

    |J−I| ≤ C ∏ |y−rⱼ| ≤ C′ |Q|.

For k=0 take I=0. Integrating the two parts against g now bounds D by C″Δ, since gQ has one sign. Adding a flush panel preserves this bound. A single shrinking open band at any interior height compared with an empty mask produces meter and eye differences both of first order in its length. This proves sharpness for the two positive eye kernels. ∎

## Seven complementary examples

Use W=2w=2 m, H=1.65 m, m=2. Layout A opens first, then alternates with B at three cuts. Require identical readings at distances s,2s,4s with a=0. To evaluate all contrasts, take differences of the following height primitives over each band. Write r=√(d²+u²) and b=√(d²+w²).

| Quantity | u | Primitive |
|---|---|---|
| Horizontal | z+a | −d arctan(w/r)/r |
| Vertical | z−e | (w/b) arctan(u/b)+(u/r) arctan(w/r) |
| Solid angle | z−e | 2 arctan(wu/(d√(r²+w²))) |

An 80-digit root solve used the three horizontal equations. Relative residuals in the internal calculation were below 10⁻⁵⁵, against a 10⁻¹⁰ target. The theorem establishes existence and uniqueness. An [independent solver](review.md) used two-dimensional quadrature and separate nonlinear roots. All 21 cut heights and 28 eye contrasts agreed within 5×10⁻¹², below the 10⁻⁷ tolerance.

At d=.50 m compare eye heights e=.30 and .65 m above the sill. Table entries are A−B as percentages of the full opening for that quantity and position. Both observables had to reverse in the same direction and clear 3 percentage points at both heights. This was an existence test over all seven geometries.

| s (m) | Vertical low | Vertical high | Angle low | Angle high |
|---:|---:|---:|---:|---:|
| .35 | 1.85 | 14.39 | 5.63 | 12.91 |
| .50 | 7.17 | −2.38 | 8.64 | 2.68 |
| .65 | 15.60 | −10.46 | 14.24 | −2.54 |
| **.80** | **23.26** | **−12.99** | **19.70** | **−4.18** |
| **1.00** | **31.21** | **−12.55** | **25.66** | **−3.79** |
| 1.25 | 38.09 | −10.08 | 31.06 | −1.98 |
| 1.50 | 42.70 | −7.39 | 34.80 | −0.01 |

For s=.80 the three cuts are about .424152, .917571 and 1.416004 m. A fourth meter at 3s differs by only .296% of full aperture, whereas lowering the nearest meter by .30 m gives an 18.53% difference. For s=1 these figures are .140% and 16.10%. This comparison uses just the prescribed geometry. It cannot establish superiority of every lowered sensor over every fourth placement. Full contrasts are [archived](meters.csv).

Rounding each cut to the nearest mm breaks exact matching. The maximum discrepancy across the original three stations and all seven cases was .139% of full aperture after rounding. The eye test still passed for the same two cases. At d=.35 six cases passed, all except s=.35. At .75 and 1 m none passed. These counts were unchanged by rounding.

![Paired openings, eye-height reversal and observer differences](figure.png)

**Figure 1.** Left shows the s=.80 masks, compressed horizontally. Middle compares normalized optical differences for both heights, with the ±3% region shaded. Lines connect tested geometries. Right plots absolute differences at unit luminance for the single-plane sharpness constructions, m=2 and e=.30. Each plane uses its own near-sill layouts. The curves illustrate differing powers, with no common noise scale assumed.

**Index illustration.** Under a hypothetical uniform diffuse luminance of 2500 cd/m² and no direct sun, [Chaloeytoy et al., Eq. 2](https://www.mdpi.com/2075-5309/10/10/180) give the simplified index .184+.0000622 E_v with E_v in lux. For s=.80, A and B produce 3277 and 2040 lux at the low eye (.388 vs .311), then 2694 and 3498 lux higher up (.352 vs .402). At s=1 the indices change from .401 vs .298 to .352 vs .401. This conversion necessarily follows the vertical illuminance order. It supplies no additional evidence for perceived discomfort.

## Stability diagnostics and one failed prediction

For six distances .50,.75,1,1.5,2,3 m and planes a=0,.30, we applied the shrinking masks at h=.20,.10,.05,.025,.0125 m. The [last log₂ ratios](scaling.csv) of absolute meter norms at successive sizes compare as follows.

| m | Flush (target 4m) | Lower (2m) | Both (2m) |
|---:|---:|---:|---:|
| 1 | 3.997 | 2.017 | 1.996 |
| 2 | 7.994 | 4.042 | 3.991 |
| 3 | 11.991 | 6.068 | 5.982 |

All nine passed the .25 tolerance. For single-plane masks the observer follow-up compared log ratios of D to log ratios of Δ. Of 24 checks, 23 passed the prespecified tolerances of .10 at a=0 or .25 at a=.30. At m=1, a=.30, e=.65 and d=.50 the last vertical slope was **−.3265**, far from 1.

A [separately planned diagnostic](warning-plan.md) found a zero of the signed contrast at h≈.02734976 m, close to the .025 m sample. The single cut is √(a²+ah+h²/2)−a=h/2+h²/(8a)+O(h³). Integrating the vertical kernel G gives signed coefficient (G(0)/a−G′(0))/4≈.0243554 multiplying h². Six more halvings gave .0241817 and slope .99465, within 5% and .05 respectively. [Direct quadrature](signed.txt) confirmed the crossing and coefficient. The local ratio prediction failed near cancellation. The uniform bound controls absolute differences and does not require monotone behavior on each shrinking sequence.

## Interpretation and limits

The vanishing horizontal projection at the sill turns a thin near-edge region into a much smaller interval in squared height. A strictly lower panel avoids that singularity. It can constrain a fixed smooth eye observable more strongly than it constrains each aperture edge. With n well-defined readings known within an absolute error η, the bounds apply to any two compatible masks using Δ≤2η. Practical accuracy would require estimating constants, sensor uncertainty and model error. In particular, the sharp single-eye exponent need not be sharp for simultaneous ranking reversals at two eyes.

Real blinds have finite depth, transmission, edge scattering and nonuniform illumination. Wall reflections, frames, gaze direction, solar patches and sensor acceptance can change the kernels. The study isolates direct diffuse geometry and does not establish a safe lighting level, human comfort criterion or controller performance. A useful external test would use a calibrated diffuse panel and opaque masks, measure the two workplanes and vertical eye positions with background subtraction and report whether residual interreflection overwhelms the predicted contrasts.

The [complete archive](README.md) supports review as a mathematical lighting study, potentially for *Lighting Research & Technology* after practical and prior-art review. AI-generated calculations and draft. Authorship remains open. No hardware or patent claim is made.
