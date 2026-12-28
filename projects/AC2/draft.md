# When opposite yaw triggers distinguish a sensor offset from directional shear

*Mathematical methods note for review. A possible venue after model validation is Wind Energy Science.*

## Abstract

Can paired wake directions and the signs of yaw commands separate a one-degree sensor offset from zero? We analyze a local two-height model with a symmetric dead band, uncertain wake gain, unknown shear interpolation and bounded trigger overshoot. The largest per-angle error at which two hypothetical records first coincide is 0.275°. This maximum occurs exactly when the range of upper-minus-lower contrasts at positive triggers intersects the reflected range at negative triggers. Some histories attain it even though every pair of events is weaker. We prove that three events always suffice to preserve the margin. Independent optimization agreed across 11,110 synthetic schedules and seven parameter settings. Allowing separate dead-band widths for the two signs destroys identification even with perfect angle readings. The numerical threshold is specific to the assumptions.

## Motivation

A directional bias can affect which apparent wind angles initiate yaw. Variation of direction with height can change wake directions observed at the same instant. [Full-scale near-wake measurements](https://doi.org/10.5194/wes-1-41-2016) show why downstream position matters. [Vane correction experiments](https://doi.org/10.5194/wes-8-1755-2023) document a more complicated error than a constant bias. [Yaw and veer models](https://doi.org/10.5194/wes-2024-107) address flow structure. Here we ask a narrower bounded-error question. Even if the same simple mapping applies across events, does a reversal make the readings unambiguous?

## Model and estimand

Record only the first trigger after each reset from a known resting state, before actuation. For sign s = ±1 and sensor bias b = 0 or 1 degree, the true local direction relative to the nacelle is u = s(d+o)−b. The half-width d lies between 3° and 5°. Overshoot o varies from 0° to 0.25°. Lower and upper wake readings share a gain A in [0.8,1.2] and a constant interpolation weight q in [0.25,0.75]. An arbitrary signed shear contrast V may vary by event.

    L = Au − qV + eₗ
    U = Au + (1−q)V + eᵤ

Each reading error is at most ε in magnitude. Angles are unwrapped. These ranges are synthetic. The test concerns synchronized quasi-static observations and a memoryless threshold at each reset. There is no absolute reference, measured shear profile or information from times without triggers.

Condition on the measured contrast D = U−L and trigger signs, leaving the common level unknown. For either bias hypothesis the observations compatible with each event form an interval in L once common parameters are chosen. Let ε* be the smallest error budget permitting **some** full series of shared observations under both hypotheses, allowing different nuisance parameters in the two explanations. At smaller errors the hypotheses have disjoint observation sets. At or above the margin a particular realized history could still distinguish them. No probabilities enter the definition.

The [primary plan](protocol.md) predicted that a single trigger direction cannot guarantee separation, while some reversals achieve at least 0.25° and others admit exact ambiguity. A schedule discriminates at ε = 0.2° if ε* > 0.2°. We enumerated all lengths one to four over both signs and D in {−4, −2, 0, 2, 4} degrees. Repetitions and permutations retain their places in the counts. They cannot add information under independent resets and deterministic error bounds.

## Results and derivation

**A reversal can be uninformative.** At both triggers take D = +4°. The same two observed pairs (0.1°,4.1°) and (−4.9°,−0.9°) fit both biases without measurement error. Both use A = 0.8 and d = 3°. For zero bias take q = 5/8 and overshoots (0.25°,0°). For one-degree bias take q = 3/8 and overshoots (0°,0.25°). The [reconstructed histories](witness.csv) include valid prior states. If all triggers have one sign, changing d from 4° to 4°+s absorbs the bias regardless of the contrasts.

**A precise condition for the strongest separation.** Number the two hypothetical worlds by b. Define C = A₁d₁ − A₀d₀ − (A₀−A₁)/8 and h = q₀−q₁. The weighted reading L+qD cancels V. Every weighted error in [−ε,ε] can be realized by equal endpoint errors. Allowing overshoot, both worlds admit a common observation at each event exactly when

    |sC + hD − A₁| ≤ 2ε + (A₀+A₁)/8.

For a finite schedule containing both trigger signs, take the interval spanned by positive-trigger contrasts and the interval spanned by **negated** negative-trigger contrasts. Intersection gives two inequalities by interpolation, whose average forces ε ≥ (7A₁−A₀)/16 ≥ 11/40. A universal witness attains 11/40 with A₀ = 1.2, A₁ = 0.8, C = h = 0. When the intervals are disjoint a small adjustment to h and C permits a strict reduction. Thus ε* = 0.275° exactly in the intersection case. See the [proof](proof.md).

![Ambiguity thresholds for one reversal and for three triggers](figure.png)

*Figure 1. A shows minimum error for overlap in degrees for each pair of contrasts with opposite signs of command. B uses two positive triggers at opposite contrasts and one negative at zero. Both opposite-sign pairs admit ambiguity at 0.025°. The three together remain distinguishable at 0.2°.*

**Three-event certificate.** At fixed ε divide the inequality by A₁. The admissible normalized coefficients and right side form a convex set in three dimensions. The event constraints alone all contain a common point. [Helly’s theorem](https://doi.org/10.1090/pspum/007/0157289) therefore limits an infeasibility certificate to the parameter set plus three events. Taking the limit up to ε* proves that some three or fewer events determine the margin, including margins below 0.275°. The triple in Figure 1 needs all three. For longer histories only the extreme contrasts of each sign need be considered. This reduction concerns the worst-case margin conditional on D, and does not justify discarding actual measured angles in a model-fit test.

## Computation and sensitivity

We replaced Ad by a variable in [3A,5A], solved linear programs for ε and verified primal feasibility, dual feasibility and equality of objectives in rational arithmetic. Each solution was mapped back to shared observations and paired trigger histories. A separate computation kept the common L values and gain-scaled overshoots explicitly. It received inputs before results. Its nominal counts reached the primary investigator before tabulation, after the primary solver was written. All seven numerical variants agreed within 4.85 × 10⁻¹¹ degree, including export rounding.

| Setting | Length 2 of 100 | Length 3 of 1,000 | Length 4 of 10,000 | Largest margin, ° |
|---|---:|---:|---:|---:|
| Nominal | 10 | 390 | 6,310 | .275 |
| Known q = 1/2 | 50 | 750 | 8,750 | .275 |
| Known d = 4° | 14 | 438 | 6,698 | .300 |
| Variable q | 2 | 54 | 974 | .275 |
| Additional common error ±0.15° | 0 | 0 | 0 | .125 |
| Overshoot up to 0.5° | 0 | 0 | 0 | .150 |
| Separate half-widths | 0 | 0 | 0 | 0 |

Entries count schedules guaranteeing discrimination at 0.2°. All ten single events failed under every setting. The maximum condition also happened to classify discrimination exactly on the nominal discrete grid. Below the maximum the largest observed nominal margin was 0.18°. This gap is grid-specific. With continuous D a small perturbation of the balanced pair can make the intervals disjoint with arbitrarily small loss of margin, since each reading shifts by at most the magnitude of its contrast change at fixed q.

For separate half-widths set d₀ = 4° and d₁ = 4°+s by sign for an exact ambiguity. With only the lower direction, arbitrary V can absorb the entire shift. With an unrestricted common angular error even a constant shift can cancel the bias when A is held fixed. Variable q lets the two worlds choose h independently at each event, removing the guarantee for the pair with opposite contrasts ±4°. Additional bounded common error simply augments the endpoint radius in the projected inequality.

A [registered follow-up](triple-plan.md) after the main results checked all 385 distinct original event sets. Minimum certificate sizes one, two and three occurred 76, 183 and 126 times. For 120 new deterministic ten-event schedules, certificates restricted to the four extremes used two events in three cases and three in 117. The 60 signed-contrast schedules all attained 11/40. None of the 60 strictly positive-contrast schedules did. Every comparison matched the exact predictions. These are algorithm checks, without sampling or prevalence interpretation.

## Limitations and implications

The contrast criterion treats the realized D values as given. They cannot be assigned freely in a wind farm. Apparent directional shear may reflect curvature, wake advection, vertical mixing or unequal gain between heights. Rotor-induced vane error, filtering, asymmetric thresholds and actuator memory may violate the trigger equations. The threshold could be smaller than field measurement errors. Synthetic checks cannot establish how often a useful schedule occurs or how to separate other biases. A practical assessment would require verified controller states, synchronized observations, independently known bias and an out-of-sample check of the shared gain and shear interpolation. The immediate use of the model is to test whether a proposed observation design has any discrimination guarantee under stated nuisance bounds.
