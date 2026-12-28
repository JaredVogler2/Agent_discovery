# B4 • Which tones promote Welch's first nonzero bin after segment mean removal?

2026-12-28 UTC. Screening and analytic derivations only. Unpadded periodic Hann with mean removal changes only the first positive bin below Nyquist. This immediate identity cannot support novelty by itself. Seek the exact sign of the change in phase-averaged power, high-frequency amplification and resolved low-bin reversals independent of starting phases.

## Definitions

Even N≥16 samples per segment. Unweighted segment mean subtracted before taper versus no subtraction. Periodic Hann w[n]=(1−cos(2πn/N))/2, n=0,…,N−1, no padding, ordinary mean of periodograms, one-sided spectrum, sampling rate 1. Frequencies u in cycles per N samples. Define K_k(u) for a unit cosine as expected one-sided power in interior bin k over uniform phase divided by 1/2, so an isolated unit on-bin cosine returns one at its bin. Use coherent gain N/2. For records compare averaged powers at indices 1 and 4, both required to be strict local maxima on the positive-frequency grid in both analyses. Bin 1 compares to 2 only, with DC excluded. Compare the peaks to each other irrespective of larger peaks elsewhere.

## Predictions and tests

* Write x=πu/N, α=π/N, s=sin²x, A=sin²α, B=sin²(2α). The proposed sign of demeaned minus raw K₁ at nonintegral u∈(0,N/2) is the sign of

  [(1−4A+2B)s²+(3A−3B+2AB)s−AB] / [(s−A)(s−B)].

  Predict a unique positive numerator root above B and below 1. Thus attenuation below 1, enhancement from 1 to 2, attenuation from 2 to a third crossover approaching √((9+√97)/2) cycles, and enhancement above that crossover except integer zeros. Prove or correct the formula. Check by direct time-domain transforms averaged over four equally spaced phases at every multiple of 1/32 bin including 0 and Nyquist for N=16,32,64,128,256. Include integer tones separately. Compare closed formulas to direct K₁ at absolute tolerance 1e−10, require sign agreement whenever predicted change exceeds 1e−12 in absolute value. Check all other interior bins unchanged to 1e−10.
* Predict K₁(demeaned)/K₁(raw) ∼ N⁶/(5π⁶) for u=N/2−1/2. Derive the limit and test N=2^m, m=4,…,14 with high-precision sums or equivalent closed formulas avoiding near-zero cancellation. Require relative deviation below 1% by N=1024. Contrast absolute power trend with relative gain.
* Full records use eight 50%-overlapped segments (9N/2 samples), N=32,64,128,256,512. Generate sums of cosines with these (u,amplitude) pairs. Predict bin 1 outranks 4 before and loses after mean removal for A [(3/4,1),(4,9/10)]. Predict the opposite for B [(5/4,1),(4,1)] and C [(1,1/(4N)),(4,1/(2N)),(N/2−1/2,1)]. In C remove the remote tone as negative control and require no reversal. Test all starting phases independently from {0,π/4,…,7π/4}, require each registered strict ordering and both local peaks with margins >1e−12 on the spectrum scale. Compare direct SciPy Welch powers (scaling spectrum) at bins 1 through 5 with summed single-tone predictions to 1e−10. Establish whether the designed averaging removes phase dependence analytically. Do not extrapolate to arbitrary hops.
* Sensitivity repeats all records for symmetric Hann at identical settings and periodic Hann with seven segments at the same hop. Also test rectangular taper with eight segments as an invariant control on positive-frequency powers. Report counts, including failures. No predictions for the first two variants. All observations synthetic and deterministic. No stochastic inference.

A sign error or failed strict prediction defeats that claim pending diagnosis. Compare existing bias theory, SciPy defaults, Welch mean estimation and windowing literature again against the findings.
