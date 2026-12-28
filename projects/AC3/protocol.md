# AC3 • Stroke spacing under quadratic resistance

28 December 2026. Prior-art screen and exploratory symbolic work only. Separate the comparison to synchronized strokes from rankings among staggered strokes. The work metric is external work against hull resistance at fixed mean speed (energy per cycle), excluding blade slip, internal work, air and losses in the athletes. No empirical performance claim.

## Model and analytical predictions

Two identical rowers offset by q cycles, identical nonnegative thrust waveform f(t) normalized to unit mean, same fore-aft center-of-mass motion x relative to the hull. Write f_q and x_q for averages of the waveform and its time translate by q cycles. Speed v_q is the positive periodic solution at mean U with nonnegative thrust scale T_q adjusted per pattern, total mass M, moving fraction μ and drag constant K.

    M v_q' = T_q f_q − M μ x_q'' − K v_q².

Let V=Var(v) and P=K mean(v³). Compare all patterns at equal period and U. Predict T_q≤T_0 and V_q≤V_0 always. Predict P_q≤P_0 if both speeds lie in [L,H] with H/L≤1+√2. Try averaging two synchronized speed traces and using their discrepancy as a nonnegative forcing term in the equation for the difference from v_q. Seek proof or counterexample. These bounds would exclude a reversal against synchronization in this regime. They leave open rankings between two staggered patterns.

## Synthetic check

For every cell of design.csv Cartesian product let t in seconds, period B=60/spm, a=t/B mod 1, drive fraction d. Use

    f(a) = (1−cos(2π a/d))(1+h(2a/d−1))/d on [0,d], else zero.
    x(a) = −X cos(π a/d)/2 on [0,d],
           +X cos(π (a−d)/(1−d))/2 on [d,1].

Forward positive. Piecewise accelerations have jumps, position and velocity continuous. X is peak-to-peak travel. Sweep offsets q=0,.01,…,.50. Use periodic integration with mean constraint or equivalent Fourier/periodic discretization. Work on all positive solutions. Flag any speed range violating the theorem condition. Discount streaks of apparent near-ties by refinement. Archive every trial and compare independently before drawing conclusions.

Primary prediction is that despite the synchronous ceiling, at least one cell's variance-minimizing grid offset incurs an excess of ≥0.0001 K U³ in mean drag power over the least-power offset in that cell. Use the lowest q for numerical ties within 10⁻¹⁰ in objective units after normalization by U² or K U³. Repeat the largest apparent penalty on a .001 offset grid over [0,.5], and report whether it persists. Also compare the acceleration-variance minimum as a separate diagnostic. No claim of universal optimality of a discrete choice. Report negative findings and all cells. Check maxima against higher time resolution and independent implementation with target absolute agreement 10⁻⁶ for normalized V and P on a primary subset d=.40, spm=30, X=.60, all h. Revisit prior art after calculation.
