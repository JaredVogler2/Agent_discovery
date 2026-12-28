# How far apart can two vibration-rejecting gravity estimates lie in one free fall?

## Abstract

Consider two averages of local accelerations computed from one synthetic drop, each with nonnegative weights and a double frequency zero. With center times spanning S periods of the rejected vibration, one period is necessary. For one to one and a half periods we prove a sharp limit on separation of effective measurement distances. Translated three-point averages attain the limit but amplify independent displacement noise. On a grid with 121 acceleration centers and a 5 Hz target the sharp separation is 14.96025 cm. Channels 7.428 cm apart reproduce the minimum-noise direct gradient contrast under the same double-zero constraint. In this illustration the constraint raises gradient noise more than fifteenfold relative to an unconstrained regression. Neither pair has been tested on an instrument.

## Question and prior work

A vertical gradient changes the acceleration reported by different weightings of a falling trajectory. Earlier work has considered [gradient estimation from absolute gravimeter data](https://doi.org/10.1088/0026-1394/38/2/6), [segment fits and linear filtering](https://arxiv.org/abs/1105.4586) and [vibration correction](https://doi.org/10.1088/1361-6501/aaa190). Vibration control also supplies [multi-impulse derivative-zero shapers](https://doi.org/10.1016/j.jsv.2018.10.038). We ask how far two effective measurement locations can be separated if both channels individually reject a tone and its first frequency derivative. We then quantify the attainable separation if their difference must reproduce the efficient signed gradient estimator. The [search log](sources.md) describes prior work and unresolved novelty.

## Synthetic model

Use positive displacement downward. At samples separated by h=0.0025 s take the mean position to be

    β₀ + β₁t + g t²/2 + Γ g* t⁴/24

plus a sinusoidal displacement of arbitrary phase. Here g*=9.81 m/s² is fixed and Γ is the spatial gradient in s⁻². This is a first-order model around release from rest, integrating the nominal acceleration perturbation Γ g* t²/2 twice. β₁ is a nuisance and products of perturbations are excluded.

Each centered second difference divided by h² rejects offset and velocity. Its mean, apart from vibration, is g+ΓH(x), with center t=h+Px, vibration period P=0.2 s, δ=h/P and

    H(x) = g* P² [(x+δ)² + δ²/6] / 2.

The constant term follows by differencing the quartic exactly. An effective distance is E[H] for a probability measure on 0≤x≤S. The local difference multiplies the displacement response by −4 sin²(πfh)/h², nonzero near f=1/P. Therefore a channel rejects both the target tone and the first derivative of its complex response exactly when

    E[exp(2πix)] = E[x exp(2πix)] = 0.                     (1)

The condition limits low-order mistuning response. It does not impose identical transfer functions at other frequencies. Nonnegative weights preserve the interpretation as an average. A signed null contrast with arbitrary gain would evade a bound on individual locations.

## The sharp distance bound

For S<1 no probability measure satisfies (1). For 1≤S≤1.5 the largest distance separation is

    Δ = (g* P² / 2) (S−1)(S+2δ).                         (2)

To prove necessity for S≤1 integrate (1/2−x)sin(2πx). It is nonnegative and has zero expectation. Only 0, 1/2 and 1 can carry mass. The two cosine equations and normalization force masses 1/4, 1/2 and 1/4 respectively. This distribution W satisfies (1), as does its translate by S−1 for S≥1.

For optimality write c=cos(2πx), s=sin(2πx)/π and define

    A = (x−1/2)(1−c) − (2x−2)s
    B = x²−3/8 − (x−3/8)c − (3x−5/2)s.

On [0,1.5] both B and 2A−B are nonnegative, strictly positive off the three atoms of W. An exact sign certificate follows below. Hence A≥0 as well. Equation (1) gives E[A]=E[x]−1/2 and E[B]=E[x²]−3/8. The distance in units of g* P²/2 exceeds or equals that of W by E[B+2δA].

Reflection y=S−x preserves (1) by complex conjugation and a constant phase factor. The distance of the reflected W minus that of the proposed channel in the same units is

    E[2(S+δ)A(y)−B(y)] = E[2A(y)−B(y)+2(S+δ−1)A(y)] ≥ 0.

Only the stated extremizers can give equality. Subtracting their distances gives (2). This proof permits arbitrary probability measures, including continuous placements of overlapping acceleration triples.

### Reproducible finite sign certificate

The [rational checker](certificate.py) covers six quarter periods with x=m/2+εu, ε=±1 chosen toward the segment, 0≤u≤1/4. Replace cosine and sine divided by π by their series around the half-period anchor, factoring out (−1)^m and the reflection sign for sine. Keep terms k=0 through 8 of degrees 2k and 2k+1, respectively. The absolute first omitted terms bound the tails because the remaining magnitudes decrease. Use both endpoints of 3.14159265<π<3.14159266, verified by alternating arctangent sums in Machin's identity. Bound each signed coefficient from below separately, subtracting absolute remainder bounds after multiplication by each affine term. All powers of u are nonnegative.

For the resulting lower polynomial with coefficients p_k, the degree-20 Bernstein controls on the segment are

    b_j = Σ_{k≤j} p_k 4^(−k) binom(j,k)/binom(20,k).

The first control is zero at anchor 0, the first two vanish at anchors 1/2 and 1, and none vanish at 1.5. All other controls are positive, with [smallest positive value](certificate.txt) above 0.00114. Nonnegative Bernstein basis functions summing to one establish the signs, including the opposite endpoints. All sign decisions use fractions.

## How much separation survives a noise constraint?

On the [registered](protocol.md) grid x=j/80, j=0,…,N, let C consist of a constant row and the four real rows of (1), and let b=(1,0,0,0,0)ᵀ. Each channel satisfies Cw=b. Let F map all N+3 positions to N+1 local accelerations. The minimum Euclidean norm position contrast u for Γ has unit response to g* t⁴/24 and zero response to 1,t,t² and sine and cosine at 5 Hz with and without multiplication by t. Under independent equal-variance position errors it uniquely minimizes gradient variance among unbiased linear contrasts with these constraints.

F has a two-dimensional null space spanned by 1 and t. Hence there is a unique q satisfying Fᵀq=u. Differencing and the notch imply Cq=0, while Hᵀq=1. Any pair attaining the minimum gradient noise at distance D>0 must differ by Dq. Write q=q⁺−q⁻ using its nonnegative parts. The two channels must be r+Dq⁺ and r+Dq⁻ for a shared nonnegative vector r. Thus the sharp separation at this noise is the LP

    maximize D, subject to Cr + D Cq⁻ = b,   r≥0, D≥0.

This is a factorization of a direct estimate. Shared mass cancels exactly. The paired estimates come from one record and are correlated.

## Numerical challenges and controls

N=79 was infeasible. Across the 41 grids from N=80 through 120, the largest absolute difference between independently optimizing the two distances and (2) was below 9×10⁻¹⁴ m. At N=80 only a coincident pair exists. At N=120 the distance extrema were 0.07606327 and 0.22566577 m. Under the direct-fit noise constraint D reached 0.07427963 m or 49.65% of the full span, above the registered 25% gate.

An [independent calculation](review.md) reproduced the final grid by residualizing the gradient column and double summation. A subsequent [numerical interval check](dual.txt) on the chosen common support {44,45,71,72} verified positive primal variables and positive inactive dual slacks with D between 0.0742796271 and 0.0742796272 m. This last check uses experimental mpmath interval arithmetic. The continuum bound uses rational calculations independently of that library.

![Separation versus span and gradient response at the largest span](separation.png)

*Figure 1.* Left, attainable effective separation versus span of acceleration centers. Right, N=120 gradient standard deviation for independent 1 nm displacement noise and worst-phase response to a coherent 1 nm sinusoid on the registered frequency grid. The two inputs are evaluated separately.

| Contrast at N=120 | Noise SD (E) | At 5 Hz (E) | Peak on grid (E) |
|---|---:|---:|---:|
| Plain fit | 653 | 4,529 | 4,614 |
| Single zero | 1,423 | 0 | 896 |
| Double zero, direct or efficient pair | 10,307 | 0 | 118 |
| Widest translated pair | 1,309,866 | 0 | 89 |

One Eötvös (E) is 10⁻⁹ s⁻². Standard deviation uses the norm of the final position contrast to preserve shared-sample covariance. The sinusoid response uses the magnitude of its complex inner product, maximizing over phase at each of 101 frequencies from 4.75 to 5.25 Hz in steps of 0.005 Hz. Zeros are analytic, with computed center responses below 10⁻⁷ E. The plain fit omits sinusoidal regressors, and the single-zero fit omits only their derivatives. The double zero reduces the peak on this grid, at substantial noise cost. The widest pair is especially noisy because it uses only a few local differences. A wider effective baseline alone is therefore a poor proxy for gradient precision.

## Limitations and interpretation

Both registered predictions hold in the stated model. There is no source of sampling variation in the proof or grid sweep. The 1 nm scale illustrates a transfer coefficient. Actual observations can have correlated noise, nonuniform sampling, recoil, decaying modes, finite light speed and different initial velocities. A sampled mistuning peak supplies no guarantee between samples. Neither the individual channel variances nor their robustness to other modes were optimized. The sharp theorem requires nonnegative averaging and covers center spans only up to 1.5 periods. Signed estimators, a different local filter or a broader vibration model could alter the result.

The likely contribution is a moment bound coupled to a noise-constrained factorization. No instrumental gain over direct fitting or priority is claimed. A possible venue is *Metrologia* after independent dynamical validation and broader prior-art review.
