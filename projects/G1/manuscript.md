# Conditioning on pooled richness makes pairwise survey overlaps negatively correlated

Research draft · 2026-12-28 UTC · No author or publication designation

## Abstract

When survey richness and the size of the observed species pool are fixed, overlaps between surveys cannot generally be modeled as independent. Under uniform sampling of labeled incidence matrices with specified row sums and no empty columns, the covariance of any two distinct overlaps is a common scalar times the product of their four endpoint sizes. The scalar is strictly negative when the pooled richness lies strictly between the largest survey size and the total number of records. We give a coefficient formula and proof of the sign. For comparison graphs without cycles we also characterize all possible overlap vectors, count their realizations and derive sharp weighted Sørensen bounds. Enumeration verified 67,347 observable forest profiles. The results isolate a source of dependence generated entirely by a constraint on what was observed.

## 1. Motivation

Measures of beta diversity compare sets of taxa between sites or dates [1]. Choosing what to hold fixed can alter an ecological null model [2]. Suppose a survey series reports each richness and the total number of distinct taxa, but identities cannot be linked between surveys. What range of dissimilarity remains possible? If all compatible allocations are equally likely, can two disjoint comparisons be treated independently?

Represent each species by a labeled column and each survey by a row of a binary matrix. Let the n row sums be r_i, their sum S and their maximum M. The G columns must each have at least one entry equal to one. Assume M ≤ G ≤ S. Write C_ij for the intersection size of surveys i and j. All uncertainty statements concern the uniform law on compatible matrices. Equivalently, choose an independent uniform subset of size r_i in each row and condition on every label appearing at least once. No species abundances, detectabilities or locations enter this law.

## 2. Dependence theorem

For n ≥ 3 and positive row sums, write

$$P(x)=\prod_i {x\choose r_i},\qquad T(x)=P(x)/x^2.$$

Let [f]_g denote the coefficient of the falling factorial of degree g in f. Put a_g = [T]_g, taking coefficients outside the degree range as zero. For any distinct unordered pairs e=ij and f=kl, allowing one common endpoint,

$$\frac{\operatorname{Cov}(C_{ij},C_{kl})}{r_i r_j r_k r_l}
=-\frac{a_G a_{G-1}+a_{G-1}^2-a_G a_{G-2}}{[P]_G^2}.$$

The right side is negative precisely for M < G < S and zero at the endpoints. This statement about two overlaps applies regardless of any other comparisons under consideration. It does not assert negative association of arbitrary functions.

### Proof

On an available subset of x labels with x ≥ M, the count before conditioning is P(x). Each overlap divided by its endpoint product has mean 1/x. Distinct overlaps are independent here. For a shared endpoint, conditioning on its row leaves the other rows independent, and the conditional distributions depend on the shared row only through its fixed size. Thus the normalized cross moment is 1/x². For 1 ≤ x < M all three count polynomials vanish. At x=0 they also vanish since n ≥ 3. No reciprocal of zero is needed.

Inclusion-exclusion over absent labels sends any count polynomial h(x) to

$$\sum_{x=0}^G(-1)^{G-x}{G\choose x}h(x)=G!\,[h]_G.$$

This identity follows by applying the sum to each falling factorial, which counts injections, retaining only surjections. Apply it to P, xT and T. The normalized covariance is therefore

$$\frac{[T]_G[P]_G-[xT]_G^2}{[P]_G^2}.$$

Multiplication by x sends coefficients a_g to g a_g + a_{g−1}. Applying this twice gives the stated expression.

For the sign, factor T as a positive constant times n−2 factors x and the factors x−j for 1 ≤ j < r_i from every row. Process factors in nondecreasing j, starting with j=0. At every step the old coefficients b_g are positive on an integer interval starting at or above j, and zero elsewhere. Multiplying by x−j gives d_g = b_{g−1}+(g−j)b_g. The support extends one degree to the right, and the left endpoint advances by one exactly when it equals j. The shifts include every integer from 0 to M−1, so the final support is [M,S−2].

The initial constant has log-concave coefficients. For g ≥ j, expanding the next difference gives

$$
\begin{aligned}
d_g^2-d_{g-1}d_{g+1}={}&b_{g-1}^2-b_{g-2}b_g \\
&+(g+1-j)(b_{g-1}b_g-b_{g-2}b_{g+1})\\
&+(g-j)^2(b_g^2-b_{g-1}b_{g+1})+b_{g-1}b_{g+1}.
\end{aligned}
$$

Every term is nonnegative by log-concavity and contiguous support. For smaller indices the difference is zero. Hence a is log-concave. For M < G < S the coefficient a_{G−1} is positive. If a_G is positive the first product in the numerator gives strictness, and if it vanishes the square gives strictness. At G=M or G=S the numerator vanishes. This establishes the claim.

![Overlap covariance for four singleton surveys](covariance.svg)

**Figure 1.** Exact covariance for the first two edges of a four-survey path with one species per survey. At G=2 there are 14 schedules. Six realize each event that a given pair agrees, and two realize both agreements. The covariance is 2/14 − (6/14)² = −2/49. The theorem gives the same value for two disjoint pairs. The independence baseline is zero at all pool sizes. Values in the plot are rounded to four decimals.

## 3. Which forest profiles are possible?

Here zero row sums are permitted. On a forest with edge set E an integer profile c is feasible if and only if

$$\max(0,r_i+r_j-G)\le c_{ij}\le\min(r_i,r_j),\qquad
\sum_{ij\in E} c_{ij}\le S-G.$$

The pairwise inequalities are immediate. Each species occupying k surveys induces at most k−1 forest edges. Summing proves the remaining inequality, related to the tree bound on event unions [3,4]. For attainment, traverse rooted components parent first. A root takes unseen labels first. A child takes the specified number of labels from its parent and fills remaining slots from outside the parent, prioritizing globally unseen labels. The lower edge bound ensures capacity. Since all unseen labels lie outside the parent, the procedure introduces exactly min(G, S−sum c) labels over the traversal. This proves sufficiency with no divisibility relaxation.

For nonnegative weights minimize the sum of w_ij times 1−2c_ij/(r_i+r_j), assigning empty/empty a contribution of zero. Begin at the lower bounds, then spend available units of the global budget on edges in descending order of 2w_ij/(r_i+r_j), skipping zero denominators. An exchange between two available units proves optimality. The lower bounds themselves maximize the sum. These are endpoints, with no assertion of a continuous attainable interval.

The exact number of matrices with a given profile follows by replacing P(x) in the inclusion-exclusion sum by

$$\prod_{i\text{ root}}{x\choose r_i}
\prod_{i\to j}{r_i\choose c_{ij}}{x-r_i\choose r_j-c_{ij}}.$$

Here impossible choices count as zero. Each factor counts the choices at one traversal step. Forest structure matters. A triangle with one label present in all three surveys has overlap sum three while S−G is only two.

## 4. Finite verification

The [protocol](protocol.md) specified the profile constraints, counts, score optimization, covariance equality and weak sign before enumeration. Strictness was derived separately and checked afterward. We enumerated multisets of nonempty binary species histories and weighted each by its number of permutations. For each G from 0 through 4 we tested paths of orders 2 through 5, stars and disjoint edge pairs on 4 and 5 vertices, a five-vertex branching tree, and a triangle as a negative control. Exact rational arithmetic avoided sampling error. The [summary](summary.csv) reports graph-specific results.

|Forest check|Result|
|---|---|
|Graph and richness combinations|20,358|
|Profiles meeting just the pairwise bounds|70,490|
|Profiles with positive count|67,347|
|Largest increase in minimum weighted sum from accounting for G|3 with unit weights, 9 with consecutive integer weights|
|Positive-margin cases with at least two edges|1,426 strictly negative and 4,935 zero normalized covariances|
|Maximum error in tested counts, scores and normalized equality|0|

The baseline gaps refer to unnormalized sums. For example, on a five-vertex path take sizes (0,1,1,1,1), G=4 and edge weights (1,2,3,4). The independent minimum is one from the first edge alone. Full coverage requires all four singleton labels to differ, giving cost ten and a gap of nine. With unit weights the same profile gives a gap of three.

An [independent recurrence](review.md) reproduced the count tables and checked the covariance values. The triangle violated the forest constraint as predicted. Counts across graph designs reuse schedules and do not represent independent samples. No p-values or ecosystem effect estimates were sought.

## 5. Scope and implications

Attachment to a common species pool can produce dependence between otherwise independent contrasts. This may matter for computing the variance of aggregate dissimilarity under a fixed-richness null. Actual observations need not follow that law. Taxon-specific occupancy, spatial correlation, shared survey effort and false absences can alter both the pool and the dependence structure. Equality of normalized covariances is distinct from equality of correlations. Pairwise covariance alone does not determine tails. The forest calculation permits arbitrary allocations among labels, so additional constraints on individual species may narrow its feasible range.

The tree inequality and coefficient techniques have substantial antecedents [3–5]. Competing-urn results [6] concern load events in bins. The specific candidate contribution here is the covariance identity with its strictness criterion for two overlapping or disjoint survey comparisons. Further work should compare that statement against random set-cover and constrained matrix results and evaluate its utility on an independently motivated null model. Potential venues for a mathematical note include *Statistics & Probability Letters* and *Journal of Applied Probability*, contingent on a fuller novelty review.

## References

1. Baselga. [Partitioning the turnover and nestedness components of beta diversity](https://doi.org/10.1111/j.1466-8238.2009.00490.x).
2. Fayle. [Varying richness need not imply non-random species co-occurrence](https://doi.org/10.1101/2020.11.04.367839). Preprint.
3. Hunter. [An upper bound for the probability of a union](https://doi.org/10.2307/3212481).
4. Padmanabhan and Natarajan. [Tree bounds for sums of Bernoulli random variables](https://doi.org/10.1287/ijoo.2019.0038).
5. Galvin and Do Trong Thanh. [Stirling numbers of forests and cycles](https://arxiv.org/abs/1206.3591). Preprint.
6. Kahn and Neiman. [Conditional negative association for competing urns](https://doi.org/10.1002/rsa.20395).

See the [source log](sources.md) for search limits and [reproduction notes](README.md) for code and data provenance.
