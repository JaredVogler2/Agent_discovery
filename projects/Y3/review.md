# Independent check of height and noise

Before receiving results the lead [projected the gradient column](independent.py) away from the seven nuisance columns by QR and normalized the residual. Double cumulative summation recovers q, the acceleration contrast giving this position fit. The endpoint equations follow from zero total and first moment. Differencing multiplies the Fourier response by a smooth nonzero factor near the selected frequency, preserving the double zero.

Write A for the five constraints and b=(1,0,0,0,0). Two channels differing by Dq are r+Dq⁺ and r+Dq⁻ for common nonnegative r. Since Aq=0 only Ar+D A q⁺=b is needed. The [output](independent.txt) at N=120 gives 0.1496025 m maximum separation and 0.0742796271 m with the direct-fit noise, or 49.65%.

## Numerical basis check after solving

The numerical common mass uses indices 44, 45, 71, 72. The [interval check](dual.py) recomputes the direct fit by normal equations and forms the basis B from those four columns of A plus A q⁺. The solution of Bv=b is strictly positive. The vector solving Bᵀy=(0,0,0,0,1) has positive dot products with all inactive columns. The upper bound bᵀy matches feasible v₅ by construction. The [checked interval](dual.txt) encloses both between 0.0742796271 and 0.0742796272 m. This checks the selected basis independently of the optimizer, conditional on experimental mpmath interval arithmetic at 50 decimal places.

## Continuum proof audit

Write μ=E[x]−1/2 and ν=E[x²]−3/8. The [rational checks](certificate.py) give 0≤ν≤2μ by taking expectations, since each omitted term is affine in x times a harmonic. The six directed quarter-period intervals cover the full domain. Each expansion uses sin(2πy)/π or cos(2πy), hence even powers of π. On 0≤y≤1/4 each alternating tail is bounded by its first term. Coefficient-wise lower bounds apply to nonnegative displacements even when the direction is absorbed into the coefficients. Positive Bernstein coefficients after the stated endpoint zeros imply strict positivity in the interior.

For H proportional to (x+δ)² plus a constant, the early gap is ν+2δμ≥0. Reflect around S/2, preserving both complex zero conditions. The late gap is 2(S+δ)μ−ν≥0 using reflected moments and S≥1. Equality with δ positive requires μ=ν=0 and only the three-point law is possible. For S<1 infeasibility follows directly from E[(x−1/2)sin(2π(x−1/2))]=0. The integrand is nonnegative throughout [0,1] and only vanishes at the three contacts. Without x=1 the remaining contacts cannot satisfy the derivative and normalization constraints together.
