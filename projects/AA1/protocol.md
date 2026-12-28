# AA1 • A minimax density contrast for synthetic falling spheres

Pretest registration. Prior work and model identities only. No numerical contrasts or design optima examined. A common speed-independent wall factor cancels in simple ratios when everything else is known. We instead allow unknown fluid density, scale and the leading inertial term. The candidate mechanism is polynomial interpolation at three speeds versus a nonzero third divided difference at four.

## Model and observable

Prescribe dimensionless terminal-speed targets x in [1/8,1], varying sphere density at fixed radius in the same tube. Observations are equivalent sphere densities in kg/m³ required for those speeds (an inverse design). For exponent n model them as

    D(x) = ρ + A x^n + B x².

Fluid density ρ∈[990,1010], scale A∈[80,120] including an arbitrary common multiplicative wall factor within that range, leading inertial coefficient B∈[0,5]. Compare n=1 to each alternative with **independent nuisance choices by hypothesis**, constant across all speeds. This is a reduced drag model. Illustrative radius 1 mm and speed scale 3 mm/s give small Reynolds number at the nominal Newtonian scale, but these are design assumptions without experimental calibration.

A report at each target has absolute density-equivalent error at most ε=0.003 kg/m³. Hypotheses are guaranteed distinguishable iff the minimum over both boxes of the maximum absolute response difference exceeds 2ε. Equality is ambiguous. Show indistinguishability by a pair of nuisance choices and their midpoint observations. Guarantee is deterministic, with arbitrary pointwise errors. Inputs other than the stated errors are fixed.

## Predictions

1. For both n=0.99 and n=1.01, any three target locations, even continuous, permit exact agreement between the two models at all observed locations. Seek an interpolation proof subject to the coefficient boxes, including clustered and repeated targets. A counterexample for either defeats the claim.
2. The single design x=(1/8,5/16,3/4,1) separates both alternatives at the specified ε. Certify by a contrast and check against the nuisance-box LP. If either fails, report defeat.
3. Determine the first separating exponent in each direction on the grid n=1±k/1000 for k=1,…,50. Compare that fixed design, four evenly spaced targets including endpoints, and **all** targets x=1/8+j/256 for j=0,…,224. Use minimax linear programs and supply small support certificates for first crossings, plus ambiguity witnesses for smaller grid departures. Check all k for reversals. No inference between exponent grid points. For the full grid, also check whether the smaller-departure witnesses extend continuously in speed by maximizing the absolute nuisance difference over [1/8,1]. If not, report a discrete-only conclusion.

## Controls and limitations

Repeat fixed-design detection with known density ρ=1000, known B=0, both known, doubled inertia uncertainty B∈[0,10], and an extra independent model discrepancy of ±0.02 x² kg/m³ per hypothesis (speed-dependent departure from a common wall/inertia curve). Also report ε=0.01 and 0.05 for the primary model. Distinguish nuisance control from empirical wall calibration. Quantify a conservative speed error that could consume the nominal density budget. Use high precision for boundary certificates and leave any unresolved comparisons separate. No prevalence estimates, apparatus claims, power calculations or inference of a constitutive exponent from real data. Seek independent verification before interpretation.
