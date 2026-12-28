# Separate analytical extension after the 135-cell result

The primary grid showed no minimum reversal. Six cells are unresolved by the sufficient speed-ratio bound based on padded sampled extrema. The following are mathematical follow-ups, not independent evidence for the failed threshold.

1. Predict an alternative synchronous ceiling with arbitrary mixtures of delays and any nonnegative normalized thrust waveform. For positive periodic solutions of the same equation, min(v₀)≥B T₀/M suffices for P_q≤P₀, requiring only synchronized data. Try bounding the positive deviation of the mixed solution from the average of translated synchronized solutions by its growth during one period. Test this condition on all stored synchronous trials using the same between-node padding as scan.py. Predict it resolves every cell. Extend the ratio bound to arbitrary delay distributions by a cubic Jensen gap estimate.

2. Test whether the agreement of all primary grid minimizers must hold in the broader momentum model. Construct a mathematical family with compensating relative movement. Use M, μ, U, K as in design.csv, B=2 s. Let θ=2πt/B, y=cos θ+cos(2θ), f=(4/3)(1−cos(2θ))² during the first half cycle and zero during the second. Prescribe periodic x through

    M μ x'' = K U²(f−1) − M α y' − 2 K U α y,

with y' a time derivative. Periodicity fixes the integration constant for velocity and we may center position. At α=0 synchronous hull speed is constant. Predict for small positive α the global optimum in z=cos(2πq), 0≤q≤1/2, tends to −1/4 for both objectives, but z_P−z_V = −α/(16U) + o(α/U) and the excess normalized drag power at the variance optimum is (3/512)(α/U)^4 + o((α/U)^4). Seek proof via periodic perturbation, plus numerical verification at α/U=.08,.04,.02,.01 with independent resolution checks. Require observed shift and penalty coefficients at .01 within 15% of the stated limits or record failure. The proposed existence result has no minimum practical effect threshold. It imposes no biomechanical or blade feasibility constraint on x. It cannot rescue the primary prediction or support empirical coaching advice.
