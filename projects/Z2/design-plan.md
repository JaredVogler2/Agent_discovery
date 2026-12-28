# Follow-up on choice of phases

2026-12-28 UTC. The original experiment favors counterrotation under the model. The following algebraic candidate was derived after observing those scores. No new numerical checks yet.

Within counterrotating schedules y=conjugate(x), maximize the worst absolute determinant of the exact three-pass inversion matrix [1,x,−r y] divided by |q| over |b|,|d|≤ρ. Predict that equally spaced phases uniquely maximize this criterion up to symmetry, with value 3√3(1−ρ²)/(1+ρ³). The lead will try to prove this with a Vandermonde factorization and averaging the denominator over three adversarial choices. This is a volume criterion. It implies no optimal classification rate or control of drift.

Check every distinct three-node subset of the twelfth roots of unity and ρ=1/4,1/2,3/4,9/10. For each use all three d on the boundary whose cube equals ρ³ times the phase product, with b conjugate to d. Require direct determinant and factorization to agree within 1e−10 absolute or relative, each schedule's minimum over those three choices no larger than the proposed value within 1e−10 and equality only on equally spaced sets. An analytical counterexample or failed equality defeats the corresponding prediction. Restrict interpretation to this design family and criterion.
