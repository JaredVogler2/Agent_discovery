# When endpoint event order conceals an interior reversal

## Abstract

Two clocks share an initial interval of equal rates. Their subsequent rate ratio increases with normalized time. The hold value giving simultaneous arrival is a decreasing convex function of duration. With an affine hold the order can switch at most twice. We determine the largest perturbation margin allowing a strict reversal between matching endpoint orders, under a bound on total hold variation. For a dimensionless exponential example the margin is 1/24. Merely assuming smooth nonincreasing holds with bounded slope permits arbitrarily many crossings. The calculation concerns ideal event times and leaves physical applicability open.

## Question and model

[Integrated retention equations](https://doi.org/10.1080/01483918808069027) and [linear solvent strength models](https://doi.org/10.1007/s10337-013-2555-y) motivate the question of what endpoint order reveals. Here we use only two abstract progress functions. There are no physical operating settings, observations or procedures.

Let D>0 be a duration parameter and h≥0 a common initial hold. Both clocks accumulate progress at unit rate through time h. Thereafter clock i has rate gᵢ(z), where z=(t−h)/D. Write Gᵢ(z)=∫₀ᶻ gᵢ(u)du. Clock i reaches its threshold Kᵢ at the first time Tᵢ with progress Kᵢ. A common additive readout delay applied to T₁ and T₂ cannot affect order. A change in h can, because both clocks make progress during the hold.

Assume K₁>K₂>0 and gᵢ continuous and positive with gᵢ(0)=1. Let g₁/g₂ strictly increase from one, optionally becoming constant above one after a positive argument. Assume F=G₁−G₂ tends to infinity. This ensures arrival for clock 1. The [registered assumptions](protocol.md) permit a finite limiting progress for clock 2, for example g₂(z)=exp(−z) and g₁(z)=1. We assign T₂=+∞ to a nonarrival. Alternatively restrict the comparison to finite arrivals or assume G₂ is unbounded, as in all numerical tests.

## The tie boundary

Put Δ=K₁−K₂. A simultaneous arrival requires h<K₂, and eliminating the common event time gives

    z = F⁻¹(Δ/D),     H(D) = K₂ − D G₂(z).

F is strictly increasing for positive arguments, so this gives the unique formal tie hold. A negative H means no physically admissible tie in the model. The sign of T₁−T₂ is the sign of h−H(D). Indeed, at h≥K₂ the second clock arrives first. Otherwise its normalized arrival argument, if finite, satisfies G₂(z₂)=(K₂−h)/D. For h>H one has z₂<z and F(z₂)<Δ/D. Thus the first clock is still short of its threshold at T₂. The reverse argument holds for h<H, which includes any nonarrival of clock 2.

Now put Q=G₂∘F⁻¹. At y=F(z)>0,

    Q′(y) = 1 / (g₁(z)/g₂(z)−1).

It decreases strictly until any terminal plateau, then remains constant. Thus Q is concave, strictly so on the initial region, and Q(0)=0. By [perspective concavity](https://arxiv.org/abs/1610.01552), D Q(Δ/D) is concave in D. Directly, with y=Δ/D its derivative Q(y)−yQ′(y) is positive since the initial slope exceeds the final slope on a nonempty interval. Therefore H is strictly decreasing and convex. H is affine for sufficiently small D when the tie lies on a terminal plateau. Elsewhere it is strictly convex.

For affine h(D), the difference h−H is concave. Its strictly positive set is an interval. Thus there are at most two sign changes and only negative endpoints can hide positive interior signs. An interior tangency without a sign change is possible when the maximum is zero. A tie on a whole nontrivial interval requires the affine part of H and precludes positive signs elsewhere by concavity. With constant h, h−H is strictly increasing, excluding any reversal between equal strict endpoint signs.

## Exact hold error margins

Take a<b with K₂>H(a)>H(b)>0. At one interior D require h below H at both endpoints and above H at D. The margin is the smallest of H(a)−h(a), H(b)−h(b) and h(D)−H(D). A positive margin preserves all three signs against pointwise hold perturbations of strictly smaller magnitude that keep holds nonnegative. The perturbed holds need not retain the nominal functional form. A margin of zero denotes no strict pattern.

Write v=min(V,H(a)−H(b)) for total variation budget V. Define

    W_aff(D) = H(b) + v (b−D)/(b−a),
    W_lip(D) = H(b) + min(v,L(b−D)).

For affine holds use W_aff. For nonincreasing L-Lipschitz holds use W_lip. In either class the sharp margin is

    min( H(b), ½ max over [a,b] of (W(D)−H(D)) ).

To prove this, any proposed margin r≥0 gives h(b)≤H(b)−r, hence r≤H(b). In the affine case h(a)≤min(H(a),H(b)+V)−r. Interpolation bounds h by W_aff−r even for increasing lines. For nonincreasing holds, h(D)≤H(a)−r and h(D)−h(b)≤min(V,L(b−D)). These bounds give h≤W_lip−r. In both cases h(D)≥H(D)+r requires W(D)−H(D)≥2r. Conversely h=W−r is admissible for the displayed optimum, and any strictly positive maximum of W−H occurs in the interior. This proves sharpness including the nonnegativity constraint.

## Synthetic example and counterexamples

Take dimensionless thresholds 3 and 5/2 and rates exp(2u) and exp(u), where u=z or u=min(z,1). Before the cap, G₂=exp(z)−1 and F=G₂²/2. Hence H(D)=5/2−√D. In the capped model, for D≤1/q² with q=exp(1)−1, the tie extends beyond the transition and

    H(D) = 5/2 − 1/(2q) − q D/2.

This line joins the square-root curve tangentially at D≈0.338697. It gives an explicit continuum of ties for a matching affine hold.

On [1,4] both models have the same tie boundary. For affine holds, W−H=√D−2+v(4−D)/3 with v=min(V,1). Its maximum is zero for v≤3/4. Otherwise the maximizing D is (3/(2v))². For nonincreasing holds with L=1/2 the maximum occurs at D=4−2v since the derivative of √D is at most 1/2. Substitution gives the margins below.

| Total variation budget | Affine | Nonincreasing with L=1/2 |
|---|---:|---:|
| 0 | 0 | 0 |
| 1/2 | 0 | 0.116025 |
| 3/4 | 0 | 0.165569 |
| 1 | 0.041667 | 0.207107 |
| 2 | 0.041667 | 0.207107 |

At V=1 the affine line h=1/2+(4−D)/3−1/24 gives the sharp margin 1/24 at durations 1, 9/4 and 4. Direct event differences there are about −0.01031, 0.01004 and −0.00925. The margin refers to holds, a different quantity from separation between event times.

![Order changes and the oscillatory counterexample](boundary.png)

*Figure 1.* Left, vertical dotted segments mark test margins for two optimal schedules. Right, a nonincreasing smooth hold crosses the tie boundary six times. The small oscillatory difference illustrates that more crossings need not be robust.

In fact no finite crossing bound survives smoothness and monotone decrease alone, even at V=1 and L=1/2. For any positive integer n use

    h(D) = 5/2 − √D − cos(2πn(D−1)/3)/(1000n²).

Both endpoints lie below the boundary and the difference changes sign exactly 2n times. The derivative perturbation has magnitude at most 2π/(3000n), smaller than the minimum magnitude 1/4 of H′. The hold is positive and decreasing with endpoint difference one. For the lower derivative bound, the perturbation is nonnegative through D=1+3/(2n). Beyond that point H′+1/2≥(D−1)/32 by H″≥1/32. This exceeds the perturbation magnitude. Thus −1/2≤h′<0 throughout. The diminishing amplitude is essential to this example.

## Numerical checks and scope

The [grid](grid.csv) crosses six threshold pairs, four exponent pairs, capped and uncapped rates, 64 durations and 25 holds. Direct inversion of the integrated clocks agreed with the predicted order in 76,800 cases, including 69 numerical ties at tolerance 10⁻¹². The two common readout delays yielded identical signs. For 1,066 nonnegative grid-duration tie holds the maximum absolute event difference was below 9×10⁻¹⁶. [Additional tests](stress.txt) checked the cap transition and examples with up to 50 changes. The [independent check](independent.txt) used quadrature, a scalar root solve and separate linear programs on sampled interior durations, reproducing the margin table to the printed precision. The proofs establish the assertions between sample points.

The duration model assumes shared time scaling and monotone relative rates. Different clock histories, deformations of the profile with duration, finite peak widths and observational noise can matter in physical interpretations. The mathematics distinguishes the effect of a hold from that of a readout offset. It does not diagnose a real delay or establish practical detectability. The [search](sources.md) was limited, particularly for patents. A possible short theoretical note for *Applied Mathematics Letters* would require a deeper comparison with existing crossing results.

See the [follow-up proof](repeated.md) for the sharp number of robust excursions at positive hold tolerance.
