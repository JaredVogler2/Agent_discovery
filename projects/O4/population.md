# Deterministic RMS check for the two transfer states

[Plan](rms-plan.md) · [Program](population.py) · [Output](population.txt)

The lead computed these ratios before receiving the simulation estimates. The calculation integrates over all subsets of the retained collections under the transfer sampling design. It conditions on the observed records. Population here refers to possible random draws from those records.

Write A for the 11-series network covariance, B for the nested 12-series version and S for the covariance of smoothed scores. Conditional on every unordered set of twelve, each omitted series is uniform and the omitted indices are independent across collections. With nine declines in twelve, omitting one of the three nondecliners preserves the flag. This gives conditional score 1/4. Below nine the score is zero, above nine it is one. Temporal covariance is bilinear in the two collection vectors. Thus S is the conditional expectation of A. Orthogonality gives

    E[(S−A)²] = Var(A) − Var(S)
    E[(B−A)²] = E[(S−A)²] + Var(B) + Var(S) − 2 Cov(B,S) + (E[B]−E[S])².

## Computing network moments

For each collection and each pair of years, partition its series by which years had a decline. A vector of selected counts across those four classes has probability equal to the product of four binomial coefficients divided by the total number of subsets of that size. Sum these weights against the product of the two scores. Terms with fewer than nine declines in either year contribute zero. This gives within-collection second moments at 11 and 12 and the cross moments between the binary and smoothed scores at 12. Diagonals recover means for binary scores. The diagonal of the cross moment recovers the smoothed mean since the smoothed score vanishes when the binary score does.

Center each collection vector over years. Write Xᵢ and Yᵢ for two such random vectors and define Dᵢ = Cov(Xᵢ,Yᵢ). Let uᵢ and vᵢ be the sums of expected X and Y vectors over all collections except i. With T years and n collections put M=T n(n−1)/2. The covariance between network statistics based on X and Y is

    [ Σᵢ uᵢᵀ Dᵢ vᵢ + Σᵢ<ⱼ Σₛ,ₜ Dᵢ(s,t) Dⱼ(s,t) ] / M².

Expand each sum of pairwise dot products about the expected vectors. Single-collection terms pair only with themselves. Products of two mean-zero residuals pair only when both collection indices match, because any unmatched collection contributes a mean-zero factor independent of the rest. No independence of years is needed.

## Checks

Run `python3 -B population.py` with Python 3.12 and NumPy 2.3.5. The toy check averages all 1,728 ways to omit one series per collection. Counts use integer combinatorics and matrix calculations use double precision.

|State|RMS of S−A|RMS of B−A|Ratio|Simulation ± one Monte Carlo SE|
|---|---:|---:|---:|---:|
|Colorado|0.000145805|0.000700137|0.20825|0.21244 ± 0.00268|
|Utah|0.000252588|0.001577665|0.16010|0.15790 ± 0.00185|

Both ratios are below 0.5. They agree with the random permutation estimates to within 1.6 Monte Carlo standard errors. The criterion targets stability relative to a nested sample of eleven. A lower error against the full collection does not follow.
