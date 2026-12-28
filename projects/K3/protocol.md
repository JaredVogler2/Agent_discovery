# K3 | Isolating common shifts from directional responses

## Scope and provenance

USGS metadata and a nonstudy 2021-03-05 access probe confirmed adjusted IAGA-2002 minute formats and USGS network locations. No planned-day outcomes inspected. Reframe the source question as a controlled detection test. A clock shift and an equal physical delay applied identically to every component are mathematically indistinguishable. Neither clock health nor the induction mechanism is known in these field records. We test imposed shifts against supplied timestamps, permitting abstention. The source is directly from the United States Geological Survey, via https://geomag.usgs.gov/ws/data/ with minute sampling, type adjusted, XYZ (ignore F), one UTC day. Use only the USGS mainland network NT. These are regional to continental comparisons, not colocated instruments.

Canonical order BOU, BSL, FRD, FRN, NEW, TUC. Use latitude and longitude metadata, longitude represented in degrees east on [−180,180]. Development days 2015-03-17, 2017-09-08, 2018-08-26, 2021-11-04. Held-out days 2023-03-24, 2023-04-24, 2024-05-11, 2024-10-11. Storm dates are purposive, not sampled, and a UTC day may include quiet periods. Cache retrievals and check dates, grids and station identity. Retry transient issues, no substitution of dates. Only day minutes 0..1439. Use nonoverlapping six-hour blocks starting 00,06,12,18 UTC. A station must have finite XYZ throughout the block (absolute value <90000 nT) and full column rank of centered first differences. Exclude entire block if any station fails. Require at least four blocks on ≥2 days in each phase, else mark insufficient. No gap filling or activity-based selection. Analyze development first and save decisions before held-out calculations. No tuning. Report exclusions.

## Estimators

First differences of XYZ in nT/min, indexed at the later minute. Orient pairs i<j. At each block minute 12..347 inclusive compare station i at t to j at t+ℓ, ℓ=−5..5. A positive artificial delay d at one station replaces its reading at t by the reading at t−d. All fits and scoring stay in the block. Estimate a single common integer lag per pair, maximizing each of:

- **V** shared-axis normalized inner product (center each component, Frobenius cosine).
- **F** frozen directional model. Regress three j outputs on nine i inputs at t−1,t,t+1 by pooled development least squares, no intercept after centering separately per block and column, using the same core t for training at lag zero. Score via Frobenius cosine of predicted vs observed centered j.
- **S** subspace alignment. Centered three-column series Q_i and Q_j orthonormalized by QR. Score ‖Q_iᵀ Q_j‖²_F/3. This allows arbitrary static invertible linear coordinate changes and refits for each lag. No assumed causal direction from this alignment statistic.

Round scores to 10 decimals before lag selection. Ties prefer smallest |ℓ| then smaller signed ℓ. Pair lag vector y lives in 15 dimensions. Let H be the edge difference map (H d)ᵢⱼ=dⱼ−dᵢ. Candidates are no added shift and exactly one station delayed by ±1 or ±2 minutes. Compare two decoders. **Raw** uses identity P. **Plane** uses P orthogonally removing the two columns of H times the matrix of station longitude and latitude. An arbitrary affine geographic timing pattern then projects to zero. This is a nuisance model, not a claimed storm wave law.

Choose candidate c minimizing ‖P(y−Hc)‖₂, breaking ties with null first then station order then −2,−1,+1,+2. Round squared distances to 10 decimals for ties. Also report certified decisions only when that norm is strictly below half the minimum Euclidean distance among projected candidate vectors. This guarantees uniqueness under the specified projected error radius, not factual accuracy of timestamps. Seek exact proof of the uniform radius and test the station geometry. No validation-derived cutoff.

## Stress controls on held-out blocks

Apply each of the 25 candidate changes to each block. Nominal labels are relative to published observations only. Secondary tests use all 25 changes after adding each of four deterministic perturbations, with the same downstream decoding.

1. At FRN transform (X,Y,Z) to (−2Y,X/2,Z+X) after differencing.
2. At FRN replace only Z increments with 0.25 times current plus 0.75 times preceding increment. This is a synthetic phase-response rival.
3. Delay each station by the longitude gradient 0.08(lon−mean lon) minutes. Implement fractional delays via linear interpolation of increments.
4. Same with latitude gradient 0.18(lat−mean lat).

As a negative control an all-component one-minute physical delay at FRN is identical to that injected clock fault. Verify algebraically. Lost coherence, dispersion, latitude, genuine propagation, timing and disturbance direction can all change measured lags. Compare directional diversity descriptively via smaller/larger eigenvalue ratio of horizontal first-difference covariance at BOU on the core, splitting each phase at its median (upper includes ties).

## Prospective predictions

Test each prediction separately and retain failures. Primary held-out metric is correct station and signed magnitude among 24 injected changes per block, no abstention for this comparison. Report nominal null false calls separately, proportions by day, perturbation and direction bin, and coverage and accuracy of the radius-qualified subset. Each day is one cluster, so do not claim 24 independent trials per block or infer prevalence. Give ranges across leave-one-day-out summaries. No multiple testing inference.

- At least half of the unperturbed injected shifts are recovered by S with Raw. The S decisions are unchanged by the static invertible transformation, subject to numerical tie checks.
- S with Plane improves pooled injected accuracy by at least 10 percentage points over S with Raw across the two geographic perturbations. Check whether this costs over ten points on unperturbed blocks. Compare V and F to test whether a more complicated score is justified.
- At least 25% of unperturbed S Plane scenarios including null pass the radius rule and at least 90% of those are correct. Empty qualified subsets fail coverage and do not establish accuracy.

Prior work on magnetometer canonical correlation and on timing calibration precludes broad novelty claims. Seek a reproducible response-invariance and geometry benchmark, including negative findings. Preserve field observations separately from simulations.
