# W3 • Registered mathematical and numerical tests

28 December 2026. Preliminary algebra, prior work and archive metadata only. No outcomes or numerical cases evaluated before this plan. The intended contribution is an exact worst-case absorption ambiguity at one frequency for a bounded angular error in two microphone pressures, including microphone swaps and an off-quarter-wave spacing comparison. This is a mathematical design study. No measured performance claim.

## Model

Lossless plane wave, known k>0. Reflectance amplitude r referred to an unknown but common midpoint has |r|≤1, absorption A=1−|r|². Arbitrary distance to a sample changes r's phase. At ports separated by d and centered there, θ=kd, the vector up to an unknown nonzero complex multiplier per run is

    vθ(r) = (exp(−iθ/2)+r exp(iθ/2), exp(iθ/2)+r exp(−iθ/2)).

Order by position. The second entry is multiplied by exp(iσδ), common unknown channel phase δ at this frequency and σ=±1 in the two channel orders. Assume known gain ratio corrected. Each observed complex line lies within angle ε of its model line, distance acos(|u*v|/(||u|| ||v||)). This noise model bounds a relative vector perturbation and permits a zero at one port. Each run may have its own error. Two worlds can share observations exactly when every model-line distance is ≤2ε. Test this equivalence by constructing common observations. No angle, gain or phase is inferred from imputed pressure at a node.

## Predictions

For a target absorption gap 0≤g≤1 let t=√(1−g), β=π/4−atan(t). For 0<θ≤π/2, predict the minimum over worlds separated by at least g of the maximum model-line distance over all runs equals

* one spacing θ with both orders, atan(tan(θ/2) tan β)
* spacings θ and π−θ about the same midpoint, both orders at each, asin(sin θ sin β).

Conjectured extremal pairs are (1,t) and (i,it), respectively, with equal delays. Include quarter wavelength as a control and show whether knowing the channel phase changes either extremum. A single order at one spacing with arbitrary phase delay should permit complete ambiguity even at ε=0. Compare with repeating the same swapped spacing at equal numbers of runs. If either formula fails, preserve the counterexample and repair only as a separate finding. A proof is required for global or sharp claims. Compare the near-standing-node case directly, including the exact zero in either component.

## Stress cases and reporting

Use θ in degrees 5, 15, 30, 45, 60, 75, 90 and g in .001, .01, .05, .1, .25, .5, .9, 1. Check explicit pairs on all cases, with geodesic midpoints and the stated controls. Verify through a separate numerical implementation operating on the original pressures. For each case test 20,000 pseudorandom pairs at exact gap, uniform first absorption in [0,1−g], independent uniform phases for r and r', uniform relative channel phase, plus a grid of the two reflection phases in 10° steps, one on the unit circle and the other of modulus t, and delay differences in 15° steps. Use NumPy default_rng(31093), θ outer loop then g. Report minima and fail any predicted bound violated by more than 1e−9 radians. This is falsification, with no statistical confidence claim. Independent reviewer receives design and formulas before the investigator's results.

Invert the bound for ε=0.1°, 0.5°, 1°, 3°. For physical scale use f=1000 Hz, c=343 m/s and compare required port separations. As a deterministic sensitivity, bound additional angular error for a midpoint change of at most 1 mm in the second setup and an uncorrected gain ratio in [0.99,1.01] relative to either order. Report a conservative ambiguity ceiling alongside ideal results. Identify what fails under unknown attenuation by a counterexample with different passive terminations giving identical local pressure fields, even under perfect measurements. No transfer to a lossy tube or general active samples. Revisit actual-formula prior work, record duplicates or incomplete access and avoid claims of priority.
