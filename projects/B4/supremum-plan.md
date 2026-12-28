# B4 • Is the Nyquist limit a sharp global bound?

2026-12-28 UTC. Post-primary analytical conjecture. The first registered checks already show increasingly large *relative* gains for u=N/2−1/2. No new frequencies tested yet. The attained large gains could be smaller than the supremum over all tones. Do not include the integer Nyquist frequency itself in a ratio when both powers vanish.

For every even N≥16 in the [periodic Hann model](protocol.md), predict the supremum of phase-averaged demeaned K₁ divided by phase-averaged raw K₁ over all real tones with positive denominator is

> U(N)=1+cos²(2α)/(4 sin⁴(α) tan²(α)), α=π/N.

Predict strict inequality for every eligible frequency and approach to U as u tends to N/2 from below. Seek a proof splitting the two gain regions using a trigonometric convexity argument near the upper edge. Address finite nonnegative mixtures of uncorrelated phase-randomized lines separately. This does not assert a per-realization bound or apply to correlated coherent sums.

Test every even N=16,…,128 and N=256,512,1024 at u=j/16 for j=1,…,8N−1 excluding integers. Evaluate sine/cosine factors or an equivalent cancellation-free expression for ratio comparisons. Additionally take offsets 2⁻ᵐ below Nyquist with m=2,4,8,12,16,20,24,32,40. Use direct finite geometric sums with ≥60 decimal digits, computing both signed frequency responses. Require the ratio to U to be strictly below one on the full probe set and within 10⁻¹⁰ of one at the closest offset for every N. Cross-check the geometric sums against the earlier closed response on these offsets using ≥60-digit arithmetic, relative agreement within 10⁻³⁰. Any new counterexample refutes the bound pending diagnosis. No fitting or inference from the selected frequencies.
