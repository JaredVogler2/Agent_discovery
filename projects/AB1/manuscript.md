# What can equally bright eclipse beads identify after the onset is missed?

Mathematical methods note · 28 December 2026 · Suggested venue: Solar Physics

## Abstract

If two eclipse beads share an unknown strictly increasing response, pairs of equal readings still identify pairs of equal fluxes. We quantify the remaining ambiguity for idealized lunar valleys after the recorded light curves have passed the first limb transition. With an assumed initial jump to at least half the plateau intensity, two wedge valleys can hide contact shifts up to 0.2071 transition widths. A wedge and a quadratic-width valley reduce this to 0.08158. These sharp numbers concern a defined onset. For the conventional intensity inflection point, finite late data can leave almost an entire width of ambiguity even for twice continuously differentiable profiles with a single inflection. A wedge with a rounded bottom in the other valley permits uniqueness from a continuous curve of exact equalities. The inverse remains unstable without further shape information. These results use synthetic geometry and do not estimate the solar radius.

## Geometry and observations

During emergence, light through a lunar valley forms a Baily's bead. [Raponi et al.](https://arxiv.org/abs/1109.3559) describe a convolution of solar limb intensity with open width, and the practical difficulties of recovering the inflection point under limited dynamic range. We consider the information left if the earliest light was missed but a later range of common unsaturated brightness is available. We assume locally parallel layers, known relative throughput, known valley geometry and known normal speed. Detector response after exposure is one fixed strictly increasing function for both beads. Saturation, unknown separate gain, additive background drift and quantization do not satisfy this model.

Use a prescribed transition width H as unit of normal progress. Write intensity, normalized by the plateau, as the CDF of X. This requires only monotonicity and saturation at the plateau in this local model. Let A(s) denote cumulative open area up to depth s, so A′ is width. Integrate over exposed layers, exchange the order of integration, then average over the exposure U uniform on [−h,h], independent of X. The flux at progress x is

    F(x)=E[A((x+U−X)₊)].

For h=0 take U=0. The models below use h≤.10 and x>2.10 with X≤2, so truncation never binds. If the two channels have equal readings at x and y then F₁(x)=F₂(y). One strictly increasing curve considered alone is uninformative on the late interval with arbitrary response, because a different strictly increasing flux curve can be mapped to the same readings by composition with its inverse. Equalities in this work are assumed known exactly unless explicitly perturbed.

## A sharp contact model

First assume X lies on [c,c+1], 0≤c≤1, with mass ≥η>0 at c. The stipulated contact c shifts the onset. Its conversion to time requires H and projected speed. If exact first light were observed the sharp contact would already be located up to known integration. This assumption about a luminous edge is deliberately separate from the smooth limb used below.

### What a pair of valleys recovers

For the first wedge A₁(s)=s² the late flux is x²−2μx+m₂+h₁²/3, with μ=E X, mⱼ=E Xʲ. For A₂(s)=a sⁿ the second flux is a polynomial of degree n in y, whose leading coefficient a is known. Its successive coefficients determine moments through n by the binomial theorem and known exposure moments.

For two wedges (n=2, a=2), three distinct equal-brightness pairs suffice to determine μ and m₂. For odd n≥3 and a=1/2, 2n−1 such pairs suffice to determine the first n moments. To prove this, suppose two worlds fit the same pairs. Subtract the equalities across worlds. If their means differ then x is a polynomial in y of degree n−1 with nonzero leading coefficient. Substituting this into the original equality gives a polynomial of degree 2n−2 if n>2. It cannot have 2n−1 roots. For n=2 the implied linear coefficient is a, so the quadratic coefficient after substitution is a²−a≠0. If the means agree, the difference of second-channel polynomials must be constant at the given points, hence everywhere. At n>2 its yⁿ⁻² coefficient forces equality of second moments. At n=2 the constant difference must equal both Δm₂ and aΔm₂, forcing zero again. All remaining coefficients now agree. Conversely equal moments through n produce identical late fluxes, even with different known exposure lengths. No minimality of the pair counts is needed.

### Maximum hidden separation

Translate the two contact positions to 0 and d, 0<d<1. Seek measures P on [0,1] and Q on [d,1+d] that agree through moment n and each have at least η at their own left endpoint. Such a pair exists exactly when η≤bₙ(d), where

    b₂(d) = (1+2d)⁻² for d≤1/2, and (1−d)/2 otherwise,
    bₙ(d) = 2 / [1+Tₙ((1+d)/(1−d))] for odd n≥3.

Here Tₙ(cos θ)=cos(nθ). In particular b₃(d)=(1−d)³/(1+3d)².

**Obstruction.** At n=2 use the square (x−d−1/2)², nonnegative under P and at most 1/4 under Q. At d>1/2 use (x−d)(x−1−d), nonpositive under Q, decreasing on [0,1] and equal to d(1+d) at 0 and −d(1−d) at 1. Matching expectations gives the two claimed upper bounds. For odd n use Tₙ((1+d−2x)/(1−d)). On the early support it is at least −1 and on the late support at most 1, by its behavior outside [−1,1]. Its value at zero is Tₙ((1+d)/(1−d)). Matching expectations gives the stated ceiling.

**Attainment.** For n=2 choose nodes 0,d,min(d+1/2,1),1+d. For odd n use 0 followed by the n+1 ordered Chebyshev extrema on [d,1]. Put mass proportional to the reciprocal product of distances from each node to all others, assigning even-index nodes (starting with zero) to P and odd-index nodes to Q. The two unnormalized totals agree. Indeed the alternating sums vanish on every monomial through degree n by taking the highest coefficient in Lagrange interpolation at n+2 nodes. After normalization the two distributions match the required moments. Every occupied node saturates its corresponding polynomial inequality except the separately accounted contact at zero. Hence the early contact atom equals bₙ(d). The late atom is larger since its distances to subsequent nodes are smaller. This proves sharpness.

| Minimum edge fraction | Two wedges | Wedge and quadratic width |
|---|---:|---:|
|0.25|0.50000|0.17041|
|0.50|0.20711|0.08158|
|0.75|0.07735|0.03279|
|0.90|0.02705|0.01182|

Values give maximum hidden shift divided by H. The result relies on a lower bound at the actual onset. As η tends to zero these limits tend to one.

## A smooth inflection target

Now let the intensity be the CDF of a continuously differentiable density f on [0,1], with f and f′ zero at both ends, strictly positive inside and strictly increasing then decreasing. The interior inflection point is its unique mode. This removes the edge atom. Unimodal moment and mode-identification problems are established topics ([source comparison](sources.md)). We distinguish finite observations from a continuum.

### Finite analytic observations can leave almost full ambiguity

Take any finite list of flux measurements whose kernels in the activation coordinate are bounded and real analytic inside (0,1). For every 0<δ<1/2 there are admissible profiles with identical measurements and modes separated by more than 1−2δ.

To see this, use the unnormalized base density f₀ with central plateau 1 on [δ,1−δ], a left shoulder S(x/δ) and a reflected right shoulder, where S(t)=3t²−2t³ for 0≤t≤1. Include the constant kernel to preserve mass. Write M for the finite vector of integrals against the kernels. Let D₀=(x−1/2)f₀ and choose an open interval J strictly inside the rising shoulder, with closure away from the endpoints. There exists a smooth ψ supported compactly inside J with Mψ=MD₀. Indeed any linear functional annihilating the image of all such test functions must correspond to a combination of kernels vanishing on J. Analyticity makes it vanish on (0,1), so it also annihilates MD₀. In finite dimension that proves membership in the image.

Normalize f₀±ε(D₀−ψ) by the common base mass. For small ε>0 the slope stays positive on the correction support because there f₀′ has a positive minimum. Outside the correction, the perturbations simply multiply f₀ by 1±ε(x−1/2). The plus profile is increasing through the central plateau. On the right shoulder its log derivative is strictly decreasing from a positive value to negative infinity since log S(t)=2 log t+log(3−2t) is strictly concave. Hence its unique maximum is beyond 1−δ. The minus profile has its unique maximum before δ by the reflected argument, taking ε small enough that the maximum lies beyond the correction support toward the plateau. Both maintain the endpoint conditions. The measured integrals are identical.

For equalities at finitely many fixed y, compute the corresponding x from normalized f₀ first, assuming the crossings are strictly late. Include the fluxes at both sets of positions in M. Both resulting profiles keep those same crossings, since each channel increases strictly. For polynomial valleys include the finitely many monomials instead, preserving **the entire late signals**. This argument allows very flat maxima. It does not cover a class with a specified minimum peak prominence or an atmosphere-based parametric shape.

### A rounded bottom can restore continuum uniqueness

For a parabolic bottom the width grows as a square root. Take A₂(s)=s^(3/2). With the wedge as first channel the exact late crossing function is

    x(y)=μ+√(G(y)−v−h₁²/3),    G(y)=E[(y+U₂−X)^(3/2)],    v=Var X.

It is real analytic beyond any open interval of late positive crossings toward infinity. Equality on such an interval implies equality on the common tail. The limit of x(y)−y^(3/4) is μ by expansion at infinity. After fixing μ, equality forces the two G functions to differ by a constant. Their leading y^(3/2) and y^(1/2) terms agree, so this constant tends to zero. The remaining expansion has nonzero binomial coefficients at every order. It identifies all moments of X−U₂, hence all moments of X by independence and known U₂. Compact support gives uniqueness by polynomial approximation. Continuation to infinity here is a property of the analytic formulas. No observation of a physically unbounded valley is required.

Uniqueness has no uniform stability guarantee on this class. In the finite-observation construction, take ε toward zero with δ fixed. Both densities converge uniformly to the normalized base and the crossing curves converge uniformly on a compact late interval with the square root bounded away from zero. Their inflections remain separated by more than 1−2δ.

![Sharp contact bound and smooth profiles with widely separated maxima](figure.png)

**Figure 1.** A, sharp contact bounds and two half-bright-edge examples. B, normalized slopes of the explicit smooth limbs at ε=.01. The two maxima are marked. Nearly equal slopes permit very different peak locations.

## Numerical checks

The [primary tests](protocol.md) used eight d values and n=2,3,5,7. Exact fractions verified the first two orders, and 85-digit arithmetic gave maximum moment discrepancy below 2×10⁻⁸⁶ for the other orders. The [independent minor calculation](review.md) verified all 32 witnesses. Maximizing the lesser endpoint mass by LP on regular supports gave worst absolute errors .000335 with 120 subintervals and .0000255 with 600. Augmenting the finer supports with extremal nodes reduced errors below 2.3×10⁻¹⁶ for orders 2 and 3, and below 1.1×10⁻¹² for 5 and 7. The full equality matrices used a rescaled Chebyshev basis with condition numbers below 4.38. At n=7 and d=.8 the ceiling is only 6.68×10⁻⁹, so absolute LP accuracy should not be interpreted as many reliable relative digits. Grid calculations do not prove the upper bounds.

Direct layer and exposure quadrature checked 720 crossings with identity and log(1+signal) responses. Maximum discrepancy was below 10⁻⁷⁷ in normalized units. At fixed y=4.5,5,5.5,6,6.5 and half exposures .05,.10, the two-wedge witnesses tested against a cubic-area valley differ in x. Each world needs an independent timing allowance equal to half the largest difference for agreement on that schedule. At d=.10,.20,1/3 the required allowances were .000899,.001772,.002946 times H. These particular pairs illustrate sensitivity to differential displacements.

For the [smooth extension](inflection-plan.md) use δ=1/4, u=x−1/2 and D=u f₀−w(a u+b u³). The two reflected bumps making up w have shape 16z²(1−z)², with z linear across [1/16,3/16] and its reflection, zero outside. Choose a and b so D integrates to zero against u and u³. Odd symmetry cancels the other two moments. Exact arithmetic gives a=1438635438/32633821 and b=−870759936/2966711. Normalizing f₀±εD yields moments of orders 0–3 equal to 1, 1/2, 3/10, 1/5. Polynomial root isolation confirmed the required shape. For ε=.01 the modes are .750104 and .249896. For ε=.0001 they are .750001 and .249999.

For the rounded valley on 41 equally spaced y in [4.5,6.5], maximum sampled x differences were 7.190×10⁻¹¹ and 7.190×10⁻¹³ times H, respectively. Independent quadrature reproduced the 164 coordinates to within 7×10⁻⁵⁹ in these units. The tiny differences result from a deliberately flat pair, with no claim about typical solar profiles.

## Implications

Different valley shapes can reduce a worst-case onset ambiguity if the intensity model includes a known jump. For an inflection target, the relevant extra information could instead be measurements inside the transition or physically justified bounds on slope shape. Common unknown response does not cancel differential seeing, throughput drift, geometry errors or finite timing resolution. The idealized late polynomial and fractional area laws require independent terrain validation. Extrapolating the simulated separations to an observed eclipse would require those checks and a defensible solar atmosphere and detector model.
