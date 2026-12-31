# AH1 literature and publication review

**30 December 2026 in New York (31 December UTC).** I read [blocks-plan.md](https://github.com/JaredVogler2/Agent_discovery/blob/05a4a34e9f6a4c0e7154514f4ebaf8c4fdb4ca32/projects/AH1/blocks-plan.md) and [protocol.md](https://github.com/JaredVogler2/Agent_discovery/blob/05a4a34e9f6a4c0e7154514f4ebaf8c4fdb4ca32/projects/AH1/protocol.md) first, then compared the literature with [proof.md](https://github.com/JaredVogler2/Agent_discovery/blob/05a4a34e9f6a4c0e7154514f4ebaf8c4fdb4ca32/projects/AH1/alternating-extrema/proof.md) at the same revision of main.

**Recommendation — revise before submission.** I found no source stating the complete ordered theorem. I did find a close reduction of the entire single-stage test to older work, including widths larger than one. The strongest candidate contribution is an explicit construction on a chain that attains the componentwise latest vector of first hits on one feasible profile, including avoidance of the first missing stage. Its importance as a standalone result remains uncertain.

## How much follows from prior work?

**Independent intervals.** Driemel, Haverkort, Löffler and Silveira, [Flow computations on imprecise terrains](https://doi.org/10.20382/jocg.v4i1a3), *Journal of Computational Geometry* 4 (2013), 38–78, §2.1 and §5.1, Definition 6 and Lemma 10 ([preprint](https://arxiv.org/pdf/1111.1651), Definition 5 and Lemma 8), analyze possibly nonplanar graphs. A minimum plateau is a connected, constant set strictly below every exterior neighbor. The inclusion-minimal sets containing a whole minimum plateau in every realization are precisely the minimal nonempty sets satisfying

$$
\min_{k\in S}U_k < \min_{j\in N(S)}L_j,
$$

where $N(S)$ denotes exterior neighbors. Write $M_b=\min_{a\le k\le b} U_k$ and $F_b=\min_{b<j\le b+w} L_j$. All prefixes below end by the last complete candidate $H$. The following reductions are my deductions.

1. Use the undirected graph on the suffix starting at $a$ with edges between sites at distances $1,\ldots,w$. For one profile, a prefix contains a strict forward hit exactly when it contains a whole minimum plateau. Its rightmost vertex hits. Conversely, let $i$ be the first hit. If the rightmost minimum through $i$ were earlier, its window would see strictly higher values up to $i$ and then values strictly above $x_i$, an earlier hit. Thus $i$ minimizes the prefix through $i$. The connected component of that minimum containing $i$ is a whole minimum plateau because the next $w$ values are strictly higher.
2. A prefix $[a,t]$ guaranteed to contain a plateau contains a minimal such set $S$ by finiteness. Write $b=\max S$. The next $w$ vertices after $b$ are all in $N(S)$. Extending $S$ leftward to $[a,b]$ can only decrease its minimum upper bound. Consequently $M_b<F_b$. Conversely, the exterior neighbors of $[a,b]$ are exactly that window, so a strict cut forces a hit by $b$. This yields the exact latest first hit or an avoiding profile if no cut exists.
3. For a weak rule, tilt both endpoints at site $i$ by $+\varepsilon i$, with $n\varepsilon$ smaller than every positive gap between distinct endpoints, ignoring an empty list. For $k<j$, $U_k+\varepsilon k<L_j+\varepsilon j$ iff $U_k\le L_j$. Thus strict tilted cuts match the weak cuts. A tilted avoiding profile $y$ has a witness $y_j\le y_i$ for each missed site. Subtracting the tilt gives $x_j<x_i$. This proves attainability of delay. The weak cut itself gives the universal upper bound by the prefix-minimum argument. Only this direction of witness transfer is needed.

**Adjacent constraints.** Even the transfer to tight coordinate intervals faces a strong objection from mathematical morphology. In [Flooding edge or node weighted graphs](https://arxiv.org/pdf/1305.5756) (2013), slides 22–24, 45 and 50, Fernand Meyer describes the highest flooding $h$ of a floor $L$ under a ceiling $U$. It lies between the bounds, satisfies $h_i>h_j\Rightarrow h_i=L_i$ on neighboring vertices, and every minimum plateau touches the ceiling.

Apply this to the same graph. Each minimum plateau satisfies the strict boundary inequality because it touches $U$ and all its higher exterior neighbors equal their floors. Hence a first hit of $h$ would imply a cut by that site. Meanwhile every adjacent bound $h_i-h_j\le c$ with $c\ge0$ holds. For a positive difference use $h_i-h_j\le L_i-L_j\le c$, since the tight floor is feasible. For weak tests choose the tilt also below every downward allowance to preserve nonnegative caps in tilted coordinates. This supplies a coupled one-stage witness by a short deduction from Meyer.

To start at $U_a$, take the maximum of the untilted witness and $q_i=U_a-\sum_{a\le k<i}d_k$. This decreasing sequence respects the caps, stays below $U$, and preserves every earlier non-hit with the same comparison partner. A delayed first hit $b$ minimizes the prefix, uniquely in the weak case. Therefore $b$ defeats all earlier windows crossing it. The remaining step is AH1’s splice at $L_{b+1}$, the next stage’s upper endpoint after reversal. I found no such ordered composition in the cited graph results. A referee could still see it as a short corollary, especially given the following earlier work on joining extrema.

## Other comparisons

| Earlier result | Implication for AH1 |
| --- | --- |
| [Villaverde and Kreinovich (1993)](https://www.reliable-computing.org/archive/reliable-computing-journal/1993/interval-computations-1993-4-pp-176-194.pdf), Theorems 3 and 5, pp. 183–191 | The width-one strict test reduces to nonincreasing feasibility. Their proof also joins selected alternating extrema of a continuous function under uniform measurement error. Claiming the first simultaneous construction in general would overreach. |
| [Gray et al. (2012)](https://dccg.upc.edu/people/rodrigo/pubs/LocalExtrema-CGTA.pdf), §2, and [Günther et al. (2014)](https://doi.org/10.1111/cgf.12359), §3 | Terrain simplification minimizes counts. Mandatory critical points identify regions and value ranges. Neither output specifies successive first-hit deadlines. |
| [Berry et al. (2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7093088/), Theorems 1–2, and [Lemire, Brooks and Yan](https://arxiv.org/abs/0709.1166) | Guaranteed extremal intervals already admit a total alternating order. Optimal alternating monotone segmentation also has linear algorithms. Their objectives differ from successive forward tests on changing transforms. |
| [Comin, Posenato and Rizzi](https://arxiv.org/pdf/1503.03974), §§3–4, and [Boerkoel and Durfee (2013)](https://cse.unl.edu/~choueiry/Documents/Boerkoel-Durfee-JAIR-2013.pdf), §2 | Failure of the strict test is exactly the multi-head constraint $x_i\ge\min_{i<j\le i+w}x_j$. Difference bounds are standard. General feasibility machinery supplies a baseline but no direct simultaneous deadline vector. |
| [Henriques et al. (2018)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol105-cpm2018/LIPIcs.CPM.2018.2/LIPIcs.CPM.2018.2.pdf), [Ghorbel and Prabhu (2024)](https://arxiv.org/abs/2408.02460), [Baird et al. (2023)](https://arxiv.org/abs/2309.10686), Proposition 3 | Possible order matches and monitoring a fixed trace address different quantifiers. The interval temporal logic exactness condition requires monotone predicates without negations. Overlapping differences use both signs of a shared sample. |

## What would strengthen a submission?

Lead with the reset lemma and the same-sign counterexample. Explain why independent per-stage optimization can fail. Give pseudocode, a linear perturbation choice, and an operation count that includes construction. [Sliding minima](https://arxiv.org/abs/cs/0610046) are established. Compare exact outputs and runtime with a general solver over increasing chain lengths and widths. A useful further result would characterize which irregular windows admit the same reset. The soundings illustrate the calculation on reused data. A meteorological claim would need independent validation and justified physical uncertainty bounds.

[Information Processing Letters](https://shop.elsevier.com/journals/information-processing-letters/0020-0190) is a plausible short algorithms venue, generally limited to nine printed pages. Novelty and significance are the main risks. [Elsevier’s policy](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals) calls for human accountability, a declaration of substantive manuscript assistance and a methods description of AI used in research. [Journal of Atmospheric and Oceanic Technology](https://www.ametsoc.org/aMS/publications/journals/journal-of-atmospheric-and-oceanic-technology/) covers balloon data analysis but would be a better fit after such validation.

## Search record

On 30 December 2026 in New York (31 December UTC) I searched the public web, followed references and inspected the linked papers. Representative exact queries for reproducing the search follow. The final two queries used the arXiv full-text index.

- `interval data time series extrema uncertain values guaranteed ordered patterns extrema time series monotonicity`
- `minima "imprecise terrains" local minima robust guaranteed intervals "watersheds" potential minima necessary`
- `"flooding" "ceiling" Meyer graphs "flooding" topographic line marker reconstruction algorithm minima graph`
- `"hyper temporal networks" multihead minimum constraint event feasibility temporal networks min-max Comin Rizzi`
- `robust temporal logic "interval" uncertainty complete exact STL dependency bounded signals value freezing`
- `order-preserving pattern matching uncertain strings guaranteed all realizations bounded difference variables ordered occurrences`
- `imprecise minima flooding uncertain terrains local extrema minimization`

This was a targeted search with variable index coverage. It cannot establish priority or substitute for expert peer review.
