# Y3 • Paired effective heights with a shared vibration notch

Registered before numerical or symbolic testing. No observational data or random draws. During planning we derived the translated three-point construction and candidate dual contacts at its support (tangency at each interior point). Their optimality, the continuum sign constraints and the attainable efficiency remain untested.

## Model and hypothesis

Use a synthetic release from rest, positive distance downwards, nominal acceleration g*=9.81 m/s². Linearized position observations at t=jh have mean β₀+β₁t+g t²/2+Γ g* t⁴/24 plus a coherent sinusoidal displacement. Γ is a local vertical gradient. h=0.0025 s, P=0.2 s, f₀=1/P. Independent position errors have unit variance for computing noise gains (also report for 1 nm). Treat g* as fixed for linearization. No field accuracy forecast.

Use local accelerations from adjacent centered second differences divided by h². Center times are t=h+Px for x in [0,S]. A channel averages accelerations with a nonnegative probability measure w. Its effective downward distance is the average of H(x)=g*[(h+Px)²+h²/6]/2. Require each channel to have zero complex response and first frequency derivative at f₀, i.e. integrals of exp(2πix) and x exp(2πix) vanish. This requires two complex zeros in the sense of multiplicity at one frequency, beyond merely canceling vibration in a channel difference.

Primary prediction for arbitrary continuous center placements (overlapping triples allowed). No feasible channel exists at S<1. At every 1≤S≤1.5, maximum effective distance separation equals

    (g* P²/2) (S−1)(S+2h/P).

The conjectured extremes are masses (1,2,1)/4 at x=(0,1/2,1) and their translate by S−1. Seek a dual proof or a counterexample. As a numerical challenge use all integer N=80,…,120, S=N/80 and x=0,1/80,…,S (positions j=0,…,N+2). Solve two LPs per N, check residuals and compare to prediction within 10⁻⁷ m. Also test infeasibility for N=79. A finite grid alone cannot confirm the primary.

## Noise endpoint and challenges

On each same grid compute the minimum-norm direct position contrast estimating Γ in a linear fit with columns 1,t,t²/2,g*t⁴/24 plus sin,cos at f₀ and each multiplied by t. Let q be its representation on local accelerations, normalized by q·H=1. Maximize D≥0 for which two feasible channel vectors differ by Dq. This LP determines how much distance separation retains the fit's gradient noise exactly. Secondary prediction at N=120 is D at least 25% of the formula above. Report the full curve. Equality of noise by itself is a reparameterization. The positive weights, channel-wise rejection and attainable separation are the substantive constraints. Clamp tiny numerical residuals only within 10⁻⁷ m for distance comparisons. Treat numerical disagreement above tolerance as unresolved until diagnosed.

Compare the translated pair, the direct fit, the same fit without either sinusoid or its derivative (baseline), and the fit with sinusoid alone (single zero). For each contrast report gradient standard deviation under 1 nm independent position noise and worst phase absolute response to a 1 nm sinusoid on f/f₀=0.95,0.951,…,1.05, including the center response separately. Use the difference of position weights, retaining shared-sample covariance. No gradient from the coincident translated pair at N=80. Check constant, velocity, acceleration, gradient, notch and derivative moments as applicable. No model fitting on the results, significance testing or claim of instrumental improvement. Seek independent verification and repeat the literature search before interpreting any positive outcome.
