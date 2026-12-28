# When can percentage rounding alone reverse a precision-weighted risk difference?

Methods note for review · 28 December 2026 · Possible venue *Research Synthesis Methods*. Authorship undecided.

## Abstract

Suppose a report gives exact study risk differences and arm sizes but rates rounded to whole percentages. Can reconstructing plug-in variances change the direction of an inverse-variance mean? With all true arm rates between 10% and 90%, we find that a reversal requires the absolute pooled Wald statistic to be less than 0.079821 times the square root of Cochran's Q. This constant is sharp in the limit even for two integer tables with equal arm sizes within each study. In a separate disclosure experiment, four studies suffice for opposite pooled means even when arm totals, exact Q and the unordered pairs of absolute effect and variance are known. The largest ambiguity in a restricted finite construction was ±0.196 percentage points. Neither result estimates how often this happens. These are deterministic restrictions on the effects of weight reconstruction with **exact signed effects**.

## Motivation and scope

Rounding can affect heterogeneity through the estimated effect and its plug-in variance [1]. Integer consistency checks such as GRIM address the compatibility of reports with possible counts [2]. A related problem is the dependence of inverse-variance statistics on Q when effects and estimated weights are correlated [3]. Here the question is conditional. Holding every study's signed risk difference fixed, can two reconstructions of the same rounded rates give opposite directions? A useful answer should distinguish a near cancellation from a large shift relative to the heterogeneity already present.

We designed two deterministic experiments. The [first](protocol.md), committed at e156644, concerned unusually extensive ancillary disclosures. Its high-Q examples prompted the [second](bound-plan.md), committed at e2843f6 before endpoint and tightness tests. We present the more general result first. We used no observed studies.

## A necessary condition independent of the number of studies

For study i let pᵢ and qᵢ be the rates, with known arm sizes nᵢ and mᵢ. Set f(p)=p(1−p), dᵢ=pᵢ−qᵢ and

- wᵢ = 1/[f(pᵢ)/nᵢ + f(qᵢ)/mᵢ],
- W = Σwᵢ, T = Σwᵢdᵢ/W and Q = Σwᵢ(dᵢ−T)².

Primes denote another reconstruction with identical arm sizes, signed differences and reported whole percentages. Both versions of every rate lie in [0.10,0.90]. We consider nearest rounding with midpoint ties excluded, half up or half even. No equality of Q, W or grand totals is required here.

**Result.** If TT′ < 0 then in each reconstruction

> |T|√W < c√Q, where R = f(0.115)/f(0.105) = 1357/1253 and c = (R−1/R)/2 = 135720/1700321 ≈ 0.07982022.

**Proof.** By symmetry consider rates ≤0.5. On this interval f increases and its log derivative decreases. Consequently the largest ratio between endpoints of a full percentage cell occurs at the first full cell, displaying 11%. The truncated cell displaying 10% has smaller ratio f(0.105)/f(0.10), and the central cell has ratio 0.25/f(0.495). Thus the supremum is R, also attained as a limit in the 89% cell. The bound applies to both positive terms of each variance and to each ratio Yᵢ=wᵢ′/wᵢ, which lies between a=1/R and b=R.

Under probabilities wᵢ/W take Xᵢ=dᵢ and μ=E(Y). Then E(X)=T, Var(X)=Q/W and E(XY)=μT′. The usual covariance inequality gives

> |T| < |T−T′| = |Cov(X,Y)|/μ ≤ √(Q/W) SD(Y)/μ.

The bounded-variable variance inequality [4] follows by taking expectations of (Y−a)(b−Y) ≥ 0. Thus Var(Y)/μ² ≤ (b−μ)(μ−a)/μ². Its maximum at μ=2ab/(a+b) is (b−a)²/(4ab)=c². The same reasoning applies with the roles reversed. This step uses familiar bounded-ratio and reverse Schwarz arguments [5,6]. The binary rounding restriction determines the constant.

**Implications.** If the unadjusted statistic |T|√W exceeds 1.96 and reversal remains possible, that reconstruction must have Q > 602.9569. Dividing this statistic by √(Q/(k−1)) gives an absolute value below c√(k−1), less than 1.96 through k=603. This is a scale comparison at the specified weights. It makes no distributional guarantee or recommendation about a random-effects procedure. A candidate calculation meeting or exceeding the bound rules out strictly opposite signs. Falling below it does not establish that compatible opposite signs exist for a given report.

**Additional analytical corollary.** A continuous interpolation using weights wᵢ^(1−t) wᵢ′^t has mean zero at some 0<t<1. From the nearer endpoint, the weight ratios to that zero lie in [1/√R,√R]. Repeating the proof, now allowing equality at zero, bounds the smaller of the two |T|√(W/Q) values by (√R−1/√R)/2 ≈ 0.0398784. The interpolation need not itself be a valid table. The bound is approached by two equal-sized studies with equal opposite effects and exchanged low and high rate pairs approaching the 11% cell edges, as constructed below with both sizes N². Thus if both nominal Wald intervals exclude zero in opposite directions, at least one Q exceeds 2415.66. This corollary was developed after registration.

## Why integer feasibility does not improve the universal constant

Let N=10ᵐ, m≥3, and M=floor(RN−40). Give the positive study MN observations per arm and the negative study N². Use differences of M and −N counts respectively, so d₁=1/N and d₂=−1/N. At arm size n the low pair starts with its smaller count floor(0.105n)+1. The high pair ends with its larger count ceil(0.115n)−1. In each case place the other count exactly n/N away toward the interior, ordering to maintain the assigned sign. All percentages display 11. World A places the positive study low and the negative high. World B exchanges positions.

Write F=f(0.105) and G=f(0.115). Each average of the two f values is within ε=1.001/N of its endpoint value since |f′|≤1 and n≥N². In A the positive study is larger and has smaller arm variance factors, hence higher weight. In B the high-to-low factor ratio is at least (G−ε)/(F+ε)>R−40/N≥M/N, where the strict inequality follows from (1+R)1.001/F<40. Thus the positive study has lower weight in B. The first world's weight ratio r tends to R². For equal opposite effects direct substitution gives |T|√(W/Q)=|r−1|/(2√r), tending to c. The limiting statement uses tables of increasing size and vanishing effects.

We computed all display cells and all integer denominators 1–1,000 under three tie rules using fractions. The largest integer variance ratio was 16647/15385 at denominator 809 for each rule. The cruder ratio 979/900 disregards percentage cell boundaries and would give c≈0.08424. Both registered constructions reversed in all seven tests m=3,…,9. The preliminary version using one count of difference and sizes M,N reached only 49.92% of c at m=9. The equal-magnitude construction reached 99.99997%.

![Variance ratios and convergence of integer examples](bounds.svg)

**Figure 1.** Panel A shows the within-cell variance ratio supremum. Panel B shows the larger absolute standardized magnitude across the two worlds divided by c. All decisions used exact squared ratios.

## Four studies with exact Q and nonzero crude difference

Now impose the earlier experiment's additional constraints. Every arm has the same n. Every effect is nonzero. In addition to exact signed differences, arm sizes and rounded percentages without ties, disclose the exact grand event total of each arm, requiring unequal totals. Disclose the unordered list of pairs (|dᵢ|,1/wᵢ) without their assignment to studies. Also disclose Q and |T|. The last two are redundant given the list because Q=Σwᵢdᵢ²−WT². These assumptions intentionally leave only a narrow ambiguity.

**Minimum.** At least four studies are required. Match entries of the common unordered list between worlds, respecting multiplicities. In each magnitude group, the numbers changing sign in opposite directions are equal because the signed effects are fixed. A nonzero reversal requires at least two entries changing sign. If every entry changes sign then the signed effects sum to zero, violating unequal totals. If only one entry keeps its sign, its nonzero weighted effect cannot cancel in the sum of the two weighted numerators, which must be zero. Thus at least two entries retain sign. For four studies this also forces the unchanged-sign pair to cancel in weighted contribution while having unequal magnitudes, and the changing pair to have equal magnitude. This statement about matched entries does not require studies to change their reported effects.

**Example.** With n=114, event counts in two reconstructions are as follows. Each count is the number of events in an arm of size 114.

|Study|Arm counts A|Arm counts B|Reported percentages|Exact difference|
|---|---|---|---|---|
|1|36, 12|37, 13|32, 11|24/114|
|2|13, 37|12, 36|11, 32|−24/114|
|3|44, 28|44, 28|39, 25|16/114|
|4|39, 57|39, 57|34, 50|−18/114|

Both grand totals are preserved at 132 and 134. The first two variance numerators in units of 1/114³ exchange 4032 and 4162. The last two contributions cancel because 16/5488=18/6174. Hence Q≈43.36 on three degrees of freedom is unchanged, the crude difference is −0.439 percentage points in both, and the precision-weighted effects are ±12740/6502959, or ±0.19591 percentage points. Exact assignment of each study's variance would remove this ambiguity.

**Finite search.** For each n=101,…,200 we enumerated a construction with first-study counts (x+r,x) and second-study counts (x+1,x+1+r), exchanging x and x+1 as baselines. Each rate was in [0.10,0.90] and every absolute effect in [0.05,0.25]. We required identical reports and distinct exchanged variances. We crossed these with all ordered pairs of unchanged studies whose effects had opposite signs, unequal magnitude and exactly cancelling weighted contributions. For each exchange, the smallest combined control weight maximizes |T| because the controls add nothing to the numerator. We used this reduction for extrema and counted all valid choices. For n≤100 each rounded percentage without ties identifies at most one count.

The search gave 17,744,056 ordered constructions across 94 viable arm sizes. The counts include symmetries. The first viable n in this family was 105. Its first example used (52,31), (32,53), (21,12) and (33,49). The maximum magnitude in this class occurred in the table above. Adding each study's standard error rounded to 0.1 percentage point retained 13,671,808 constructions, including the first but excluding the displayed maximum. The remaining maximum was 0.18800 percentage points at n=123. These extrema refer only to the specified family.

For the first, maximum and precision-restricted maximum examples we enumerated every admissible whole table. In each there were two fully compatible assignments before the added standard-error disclosure. An outer calculation independently reusing compatible variances within each magnitude group attained the same two extrema. Equal weighting always fixed direction. The respective |T|√(W/Q) values were 0.00223, 0.01045 and 0.00953.

Multiplying every count and size in the n=114 example by an integer s leaves T fixed and multiplies W and Q by s. The first s with |T|√(sW)>1.96 is 812. This preserves the original release equivalence between the scaled versions while giving Q≈35,207. Such a large Q challenges the common-effect premise. Literal duplication of observations cannot increase independent information.

## Interpretation and limitations

Providing exact signed effects removes direct rounding uncertainty in the effects. In a release giving only rounded percentages, the differences themselves may vary, outside both arguments. The examples isolate a failure of assigning uncertainty under incomplete reporting. Individual exact arm counts would resolve it. The 10%–90% restrictions matter because near-zero variance factors can make the ratio much larger. The bound is universal for the stated class, whereas the four-study size minimum uses a more restrictive disclosure model. Neither applies automatically to log ratios, continuity corrections, covariance across studies, adjusted effects or re-estimated random-effects weights. The examples do not measure clinical or practical importance.

Independent implementations checked the [finite search](review.md) and [bound tests](bound-review.md). [Archived inputs and reproduction instructions](README.md) and the [search record](sources.md) accompany the note. The search is incomplete. The core variance and covariance inequalities are classical. The specific contributions proposed for review are integer sharpness under arm rounding and the minimum disclosure-equivalent construction.

## References

1. Tobol. [Rounding in data deposits distorts meta-analytic heterogeneity](https://doi.org/10.2139/ssrn.7308824), SSRN.
2. [The GRIM Test](https://doi.org/10.1177/1948550616673876).
3. Shmalo. [The null mean of inverse-variance weighted meta-analysis statistics and its dependence on heterogeneity](https://doi.org/10.5281/zenodo.25718196), Zenodo deposit.
4. Bhatia and Davis. [A Better Bound on the Variance](https://doi.org/10.1080/00029890.2000.12005203).
5. Rukhin. [Information-type divergence when the likelihood ratios are bounded](https://doi.org/10.4064/am-24-4-415-423).
6. Otachel. [On Pólya–Szegö reverse of Schwarz's inequality](https://doi.org/10.1002/mana.201800485).
