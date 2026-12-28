# H4 • Can integer positions distinguish scaling changes from hard rounding?

2026-12-28 UTC. Algebraic exploration and prior-work screening only. No test outputs inspected. This is a measurement model for hard unit-pixel digitization of positions. It excludes ordinary subpixel fits unless rounded again.

## Target

On one axis let Zₜ be unrounded displacement from a reference frame and Yₜ=floor(U+Zₜ) the displacement in reported pixels. A common starting phase U uniform on [0,1) is independent of the displacement process, as with an independent random grid offset. For positive integer k≥2, test the scale-law null Z_{k²t} equal in distribution to k Zₜ. It includes driftless Brownian motion and arbitrary static mixtures of diffusivities. Define Bₖ(y) by rounding y/k randomly to a neighboring integer, preserving its mean conditional on integer y. Predict the exact observable law

    Yₜ  = in distribution  Bₖ(Y_{k²t}).

Two summaries for the longer lag L=k²t and r=Y_L mod k are

    D = k² E[Yₜ²] − E[Y_L²] − E[r(k−r)]
    F = Pr(Yₜ=0) − E[(1−|Y_L|/k)₊].

Both should vanish without fitting a diffusivity or a quantization variance. For k=2 the correction in D is the odd displacement probability. Against a common nondegenerate centered Gaussian scale family with SD σ at t and σ k^(2H) at L, predict D positive and F negative for H<1/2, reversed for H>1/2. Larger displacement variance per elapsed time can therefore be distinguished from hard rounding under that model. The converse for unrestricted laws should fail. Explore whether even the paired recorded law can coincide for latent models with different second-moment ratios.

## Confirmation

1. For σ in {1/16,1/4,1,4}, k in {2,3,4}, H in {1/4,1/2,3/4}, integrate the Gaussian density against pixel rounding probabilities at each lag. For the short lag use the analytic normal truncated-moment formula. For the long lag use independent numerical quadrature of the triangular response over each pixel interval, with tails beyond 12 SD plus padding excluded. Compare the short law to the transformed long histogram by total variation. Compute D, F, and D rivals omitting r(k−r) or subtracting the independent uniform-error prediction (k²−1)/6. Any null TV or absolute corrected residual exceeding 1e−8, or any wrong alternative sign, fails the corresponding prediction. Require a nonzero error above 1e−3 for each rival in at least one null case. Compare apparent diffusion via E[Y²]/(2 lag) across the null pairs.
2. At k=2, σ=1/4 and 1, repeat the null with a pixel-center start U=1/2. Separately add independent centered Gaussian frame errors of SD 1/4 pixel before digitization, retaining uniform phase (add 2·(1/4)² to each displacement variance). Predict at least one TV above 1e−3 for each violation. Report F and D to expose confounding.
3. Simulate paired frames at t=1 and L=4 for 200,000 independent tracks per cell, using NumPy PCG64 seed 20261228 in order σ=0.25 then 1, and H=0.25,0.5,0.75 within each. Use bivariate normal increments with SDs σ, σ·4^H and covariance σ²(1+4^(2H)−3^(2H))/2 (fractional Brownian levels). Draw one common independent U per track. Estimate F as the mean bounded paired contrast in [−1,1]. For all six cells use simultaneous two-sided Hoeffding half-width sqrt(2 log(12/0.01)/200000). Require all six population F values inside, both null intervals covering zero and at least one interval excluding zero in the predicted direction for each alternative H. Archive aggregate paired counts. These tests concern simulated independent trajectories. Overlapping windows on one track do not justify these intervals.
4. Check the exact null for a symmetric two-point displacement ±1/4 at t and twice the same displacement at L, sharing the sign. Compare with a hidden alternative whose signed short displacement is randomly zero or half a pixel with equal probability and whose long displacement is half a pixel in the shared direction. Predict identical joint law of rounded displacements despite different MSD ratios. Enumerate U by equal quarter cells and use integer fractions. This control tests necessity versus sufficiency, not Brownianity.

Report residuals, failures, effect sizes, parameter sensitivities, prior art and identifiability limits. Pixel size and units are fixed across lags. No empirical trajectory evidence or model-selection claim.
