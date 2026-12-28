# AG1 • What part of incident wave power survives directional compression?

28 December 2026. Metadata only, including station coordinates, frequency grid, deployment depths, QC definitions and sparse timestamp index. No spectrum values screened. Preliminary symbolic work identified a candidate reduction of a two-arc moment problem. The study concerns source-direction data at a point in deep water, with no hindcast of actual breakwater conditions.

## Fixed input and checks

Use CDIP archive 100p1, Torrey Pines Outer, version identified by history timestamp 2026-06-11T16:34:49Z. Twelve near-monthly snapshots at zero-based indices 414000:1440:429840 inclusive from the static historic archive. Metadata suggest calendar 2025. Request waveTime, waveFlagPrimary, waveFlagSecondary and bands 5 to 25 inclusive (.05–.20 Hz), waveFrequency, waveBandwidth, waveFrequencyFlagPrimary, waveEnergyDensity, waveMeanDirection, waveA1Value, waveB1Value, waveA2Value, waveB2Value. Archive unscored text values. No replacement. Keep only waveFlagPrimary=1. For each kept time use bins with frequency flag 1, positive energy density and positive width. Check that atan2(b1,a1) in degrees matches the recorded from-direction modulo 360 within 1° when the first harmonic magnitude exceeds .05. If convention fails systematically stop and examine metadata before scoring.

Set mⱼ=aⱼ+i bⱼ. Predict that these are the cos and sin moments in clockwise from-bearing coordinates. Reject bins with missing or out-of-range coefficients, failed angle check, or λmin≤10⁻⁶ for M=E[(1,X,Y)(1,X,Y)ᵀ], X=cos θ and Y=sin θ (θ a relative bearing). Condition on reported coefficients, do not repair. Keep snapshots with valid-band weight ≥95% of all finite positive frequency-flag-good weight in this range, and require all 21 energies nonnegative and finite. At least 8 snapshots must survive for a primary conclusion. Archive attrition and band weights. Retained bins are free to vary independently, with no frequency smoothness or directional prior.

## Target and predictions

Use deep-water linear group velocity and band midpoint frequency f, density S and width df. Omnidirectional weights w=S df/f (common ρg²/(4π) factor cancels). A face pointing toward from-bearing N=180°,225°,270°,315° receives the fraction Σw E[max(X,0)]/Σw where X=cos(bearing−N). Signed net is Σw E[X]/Σw. Bound each bin independently over all probability measures matching both harmonics, allowing arrivals from either side. Compare with the first two scalar moments alone giving [(x+max(|x|,a))/2, (x+√a)/2] where x=E X, a=E X². Compare a Lygre–Krogstad two-moment maximum-entropy reconstruction integrated at fine angular resolution. Check reconstructed moments and flag deviations >10⁻⁶. Include no-data isotropic and point-direction analytical controls.

Primary prediction for the retained snapshots is median sharp interval width for N=180° at least .05 of omnidirectional power AND median paired excess of that width over N=270° at least .02. Failure of either fails the prediction. Report all four faces and both endpoints. No random sampling, significance tests or inference about a season. Compare with numerical isotropic mixing mⱼ→.99mⱼ and with face angles shifted together ±5°, same bins. These are sensitivity tests, not calibrated sensor uncertainties.

## Mathematical and numerical checks

Write x=EX, a=EX², b=EXY. Predict the exact feasible set for h=E[|X|(1,X,Y)] satisfies

    hᵀ M⁻¹ h ≤ a,     h₀ ± x ≥ norm((h₁,h₂) ± (a,b)),

using both signs. Prove equivalence for positive definite M and handle degenerate controls separately. Minimize and maximize (h₀+x)/2 by second-order cones. Try producing finite atom witnesses via the two half-circle moment matrices, checking moments and flux within 10⁻⁶. Archive any failures. Compare at least the first retained time's spectra with independent continuous or discretized angular optimization for N=180°,270° (normalized integrated tolerance 10⁻⁴). Report solver uncertainty and disagreement. Repeat the prior search for the actual claims.
