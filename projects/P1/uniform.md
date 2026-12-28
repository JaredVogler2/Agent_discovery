# At the isolated vacancy threshold the stability neighborhood is uniform in bond norm

Additional lead argument for the [registered question](uniform-plan.md), with an independent derivation by the T3 reviewer. Use [the original notation and local quartic calculation](proof.md). Constants below do not depend on the periodic size N≥6. The same argument covers compactly supported displacements in the infinite punctured lattice. Energies there mean differences from the reference.

## Filling one missing site

Let D be full vector differences, S their scalar longitudinal projections, each surviving edge taken once. Fill the missing site with the mean of its six neighbors. On the two-shell patch the squared extension norm of the six restored edges is bounded by a constant times the sum of squared extensions on the patch before filling. Indeed [exact rank](rigid.txt) from [the integer matrix](rigid.py) gives 33 for 36 displacement coordinates. The three independent infinitesimal rigid motions are therefore the full kernel. Each extends rigidly by the averaging rule, so the new extensions vanish on that kernel. Finite-dimensional norm comparison on its complement suffices. The patch uses only unwrapped edges and embeds in every cell considered.

On the full lattice Fourier transformation gives weights w₁,w₂,w₃ equal to the squared chord lengths between the three unit complex numbers 1, exp(iθ₁), exp(iθ₂) for the three bond directions. If W is the largest weight, the next is at least W/4 by the triangle inequality. The two corresponding unit directions have absolute dot product 1/2. Their summed projection matrices have least eigenvalue 1/2. Thus the longitudinal symbol dominates W/8 times the identity and the full difference symbol is bounded above by 3W times the identity. Parseval and the extension show

    ‖Su‖₂ ≤ ‖Du‖₂ ≤ K ‖Su‖₂.

This allows arbitrarily small acoustic frequencies. It does not imply the same bound on the ℓ² norm of u.

## Uniform local expansion

Small ‖Du‖₂ keeps every present bond below 1.1 in length. It also prevents distant sites from entering the cutoff. In the covering lattice, a shortest full-lattice path between surviving sites of separation r has length at most 2r by triangular coordinates. Reroute each passage through a hole around its intact ring, replacing two steps by at most three. Periodic copies of the vacancy are at least six steps apart. Thus the distance after displacement is at least (1−3‖Du‖₂)r. For r≥√3 this exceeds 1.4 for sufficiently small norm.

Expand the resulting fixed polynomial energy in the local differences. The reference has zero linear term. Every degree-m multilinear term, m≥2, is bounded uniformly by a constant times the product of the m difference norms. For each monomial sum, bound all but two factors by their suprema and use Cauchy–Schwarz on the remaining two. Each bond occurs in only boundedly many neighborhoods. This applies also to finite-support fields.

Write u=tv+y by projecting Su onto Sv, where v is the alternating tangent field normalized as in the quartic calculation. Then |t|+‖Dy‖₂ ≤ C‖Du‖₂. On the range perpendicular to Sv the shell matrix in the bond variables has largest eigenvalue 15 instead of 18. Indeed the nonzero spectra of (SZ)(SZ)ᵀ and ZᵀHZ agree. Thus the critical quadratic energy Q(y) is at least ‖Sy‖₂²/12.

With A=2153/2 and L the cubic coefficient linear in y, retain

    Q(y) + t² L(y) + A t⁴.

The pure cubic vanishes by symmetry. All omitted terms are bounded in absolute value by C(|t|+‖Dy‖₂)(t⁴+‖Dy‖₂²) near zero. In particular |t|³‖Dy‖₂ ≤ |t|(t⁴+‖Dy‖₂²)/2.

## Keeping a quantitative transverse margin

For t nonzero set w=y/t². Reserve half of Q(y). Divide the remaining retained terms by t⁴. Averaging w over the dihedral group preserves L and cannot increase the convex Q. For the invariant field the moment differential vanishes and the [same patch bound](proof.md#5-nonlinear-stability-exactly-at-the-isolated-threshold) applies, now with half the quadratic matrix:

    Q(w)/2 + L(w) + A ≥ min_z [zᵀ M z/4 − a − 15b + 4c + A]
                        = A − 2(A − 4283/4) = 1065.

The last equality follows by doubling the original minimizer. Therefore the retained expression dominates 1065 t⁴ + ‖Dy‖₂²/(24K²), including t=0. Absorb the omitted terms by taking ‖Du‖₂ sufficiently small. This proves the registered estimate. No assertion concerns the numerical size of this neighborhood, a global minimum, thermodynamic phases or an empirical material.

## Cross-check and prior work

Before seeing the lead argument, a separate AI reviewer proposed the same fill rule, the half-quadratic bound and a sharper full-lattice constant. Indeed the symbol has trace T=Σwᵢ and determinant 3Σᵢ<ⱼ wᵢwⱼ/4. Heron's inequality for the triangle with squared sides wᵢ implies Σᵢ<ⱼ wᵢwⱼ≥T²/4. Thus the least eigenvalue is at least T/4. The weaker estimate above suffices. Both derivations use the same previously checked patch polynomial. This is an internal check only.

The extension and stability techniques are related to [vacancy analysis](https://doi.org/10.1090/S0025-5718-2013-02687-7) and [boundary conditions for crystal defects](https://doi.org/10.1007/s00205-016-1019-6). The specific claim concerns the singular threshold of this constructed model.
