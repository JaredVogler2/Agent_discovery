# AC2 • When reversing yaw direction still leaves an ambiguity

Registration before computation. Literature and design algebra only. Artificial, dimensionally specified examples, no turbine operations or empirical claims. We study two discrete hypotheses in a local model and seek a sharp margin for discrimination. A real wake can violate this model. No attempt to infer offset from an absent command.

## Inverse experiment

Use quasi-static, independently reset histories. A controller resting inside a symmetric dead band first requests yaw in sign s ∈ {−1,1} when the sensed angle reaches or exceeds the band edge in that direction. Retain only this first trigger, before actuation. True local wind minus nacelle angle u (degrees) enters the sensor as u + b. Test b = 0 versus +1 degree throughout. Dead-band half-width d is unknown in [3,5] degrees but fixed within each world. The triggering sample has u = s(d+o)−b with unknown overshoot o ∈ [0,0.25] degrees. A previous sample strictly inside is possible by moving at most 0.5 degree. Assume measurements synchronized to that flow, using unwrapped signed angles in a fixed nacelle frame. No absolute vane, heading history or free-stream reference available.

Two measured wake angles L and U at lower and upper heights are modeled as

    L = A u − q V + e_L
    U = A u + (1−q) V + e_U.

A ∈ [0.8,1.2] is an unknown constant gain, q ∈ [0.25,0.75] an unknown constant interpolation weight for canceling directional shear. V is unconstrained latent vertical angle contrast, varying between events. Both measurement errors are bounded in absolute value by ε per event. No distributional assumptions. The observed contrast D = U−L is a conditioning statistic. Neither hypothesis knows V. Allow different values of nuisance variables in the two explanations. Ranges are synthetic challenges, without claims that they describe a particular instrument.

Define ε* as the least ε for which one sequence of observations at the specified signs and observed D can fit both hypotheses. Equality means ambiguity. With unconstrained V, eliminating it leaves a weighted angle L+qD subject to error ε, and every such error can be realized by equal endpoint errors. P = Ad makes the trigger terms linear. Check both the optimization and construction of matching two-world histories.

## Predictions and checks

* No positive margin for just increasing triggers, even at many contrasts. A reversal alone can still leave zero margin at identical D = +4. In contrast, predict the maximum ε* over any number of events with |D| ≤ 4 is at least 0.25 degree. Predict this maximum is achieved by two opposite triggers at D = +4 and −4 and by three triggers (+,+,−) with D = (−4,+4,0). Seek exact upper and lower certificates and a general characterization of what changing D contributes. Classify discrimination at ε = 0.2 degrees.
* Enumerate every sign and D sequence of lengths 1 through 4 using D ∈ {−4,−2,0,2,4}. Report all margins, not prevalence estimates. Check for duplicates due to permutation. Compare only lower angle (drop U and D entirely), known q = 1/2, and known d = 4 as separate controls.
* Stress each case with q allowed to change arbitrarily within its range between events, with per-event additive common-mode angular error of 0.15 degree beyond ε, with overshoot doubled to 0.5 degree (permit a previous increment up to 1 degree), and with sign-dependent d positive and negative independently in [3,5] held across repetitions of that sign. Predict loss of discrimination at ε = 0.2 for the two opposite ±4 triggers under variable q and under independent half-widths. Free common offset in both channels should erase all discrimination.
* Numerical tolerances 10⁻⁸ degree for agreement. Resolve threshold ties with exact calculations. Request independent verification on the input grid before disclosing outputs. Reject the claim if examples or maximum fail, or if the projected witnesses have no realization. Discuss relevance of actuator memory, unknown time delays, wake curvature and shear dependence. Repeat prior-art checks for any surviving result.
