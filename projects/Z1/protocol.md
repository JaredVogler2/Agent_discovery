# Z1 • Rotations and finite-field calibration

The broad affine recovery question is familiar in two-dimensional self-calibration. We test a narrower stability theorem for dense synthetic coordinates only. No actual sheets, provenance, material estimates or measured scanner errors. During planning we identified approximate returns from integer combinations of shifts and a candidate periodic ripple. No numerical tests yet. Unverified exponents below are motivated by balancing accumulated consistency errors against derivative regularity.

## Idealized relative model

Fix B=[−3,3]², core C=[−1,1]², quarter-turn R(x,y)=(−y,x), e=(1,0). A latent alternative factorization of a reference image is a change of coordinates F=identity+f from a sheet model into scanner coordinates. The reference absorbs this change exactly via the inverse. Other views use the same known rigid placement T in both explanations. Require

    ‖F(Tx)−T(F(x))‖₂ ≤ ε whenever x and Tx are in B.

This is a paired discrepancy in latent coordinate units. It does not presume that raw pixel errors or unknown shifts already have such a bound. Continuous dense correspondence is assumed. Let f be globally C¹ with operator norm of Df≤1/2 and Df Lipschitz with constant one in Euclidean norms, so F is invertible. Report displacement M=sup_C ‖f‖₂ and local directional contrast A=sup_C |∂₁f₁−∂₂f₂|, a linearized normal strain difference. Consider reference plus R, then add translation by e, then also translation by √2 e. Use 3e/2 instead of √2 e as commensurate control.

## Predictions and tests

1. Characterize the exact affine freedom for the reference and R and for the added translations. Exhibit two smooth nonlinear factorizations that give identical scan coordinates but differ in local directional contrast even with e and 3e/2 in addition to R. Show why directional deformation in an unknown historical print would not by itself identify paper shrinkage.
2. With e and √2 e in addition to R, predict exact identification on C at ε=0. As ε decreases predict sharp worst-case orders Θ(ε^(1/3)) for A and Θ(ε^(2/3)) for M. Prove both upper bounds on the finite domain and construct matching lower examples, or disprove. Check how the result changes if just ‖Df‖≤1/2 is retained without common derivative regularity. No claim that this many views are necessary among arbitrary transforms.
3. Use ε=10^(−j), j=3,6,9,12,15. Test integer pairs starting at (p,q)=(1,1) and iterating (p+2q,p+q) through the first q≥10⁶. For each return q√2−p verify a path of q positive √2 steps and p negative unit steps that stays in B for every starting point in C. For each ε tabulate certified numerical upper bounds on A,M from the proof and lower examples optimized over the listed pairs. Validate sample factorizations on the synthetic coordinate lattice B∩(ℤ/8)² (coordinates integer multiples of 1/8), plus off-grid ripple extrema, against each transformation where both points lie inside B. Use analytic bounds for all points, stable arithmetic for high frequencies, and independent review. A finite grid alone cannot confirm either continuum exponent. Check for periodic aliasing and loss of the upper rate under rational shifts.

All continuity, registration and smoothness assumptions are part of the mathematical stress test. Search again after results. No application to a historical sheet without verified physical provenance.
