# X3 • Order changes in a dimensionless two-clock model

Mathematical investigation only. No real materials, laboratory procedure, measurements or operating parameters. Before registration we derived a candidate boundary by eliminating a shared event time and noticed square-root simplification when exponents have ratio two. The synthetic constants below are deliberately chosen for analytic tractability. No tests or empirical data inspected.

## Model

For duration D>0 let a common hold h≥0 precede two dimensionless clocks. Before h, both advance at unit rate. After h, at elapsed time t−h, channel i advances at gᵢ((t−h)/D). Its event is the first time cumulative progress reaches Kᵢ>0. Focus on K₁>K₂, gᵢ(0)=1, gᵢ continuous and positive, ratio g₁/g₂ strictly increasing past zero up to an optional terminal plateau above one, constant thereafter. Assume ∫₀^∞(g₁−g₂)=∞. In particular use gᵢ(z)=exp(Sᵢ min(z,1)), S₁>S₂>0 and the uncapped variant exp(Sᵢ z). A clock readout delay added after computing both events is a separate control.

## Structural predictions

1. A tie is described by a single formal hold H(D), convex and nonincreasing in D. Later arrival of channel 1 corresponds to h>H, including events reached during the hold. Cover ties above the plateau transition and H<0. Test whether any affine h(D) admits at most two sign-changing crossings, with the positive sign set an interval. Characterize tangencies and continuum ties. Check whether a constant hold can allow same strict endpoint order with the opposite interior order.
2. For arbitrary duration endpoints a<b with K₂>H(a)>H(b)>0 and affine holds taking nonnegative values with variation ≤V, determine the sharp supremum of the common strict hold margin for negative signs at both endpoints and a positive interior sign. This margin is min(H(a)−h(a),H(b)−h(b),h(D)−H(D)) at one interior D. It measures independent pointwise additive hold error preserving all three signs. Test the candidate
   min(H(b), max over [a,b] of [H(b)+min(V,H(a)−H(b))(b−D)/(b−a)−H(D)]/2).
   Zero means no strict pattern. Show sharpness or give a counterexample. Compare arbitrary nonincreasing holds with Lipschitz constant L under the same variation limit. Challenge whether the two-crossing bound survives smooth nonincreasing holds.

## Checks

Use K₁=3, K₂=5/2, S₁=2, S₂=1, a=1, b=4, V in {0,1/2,3/4,1,2}, L=1/2. Require a positive margin under V=1 and no reversal for V=0. Use direct event evaluation as an independent route to verify the extremal sign pattern. For the plateau stress case extend the domain down to D=1/8, including 1/4 and 1/2.

Numerically compare boundary signs with direct inversion for every pair (K₂,K₁−K₂) in {1,5/2}×{1/4,1/2,2}, slopes (2,1),(3,1),(3/2,1),(1,1/2), capped and uncapped, D=j/8 for j=1,…,64 and h=k/8 for k=0,…,24. Check common readout shifts 0 and 7. Class as numerical tie within 10⁻¹² dimensionless event or hold units, recheck any disagreements at ≥50 decimal digits. Include direct checks of selected affine and nonlinear counterexamples to stronger claims. No significance tests, implementations or empirical extrapolations. Seek independent review before interpretation.
