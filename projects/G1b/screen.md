# G1b • Matched degrees and first-return variance

**Decision, 2026-12-28 UTC.** Park before enumeration. The suggested explanation is already available from standard return-time and resistance formulas. The finite ranking of graph pairs might still be unreported, but evaluating a known scalar for every entry of a small existing atlas would provide a table rather than a new explanation. This is a negative novelty screen. No graph examples were tested and no extreme pair is claimed.

## Reduction to prior results

Consider a finite simple connected undirected graph with at least one edge, m edges, degrees $d_x$, unit edge resistances and stationary weights $\pi_x=d_x/(2m)$. At vertex v let $T_v^+$ be the first positive return time and $\mu=2m/d_v$. Let $H_{xv}$ be the mean time to hit v, taking $H_{vv}=0$. Put $h_v=\sum_x\pi_x H_{xv}$.

[Peng et al., *Analysis of fluctuations in the first return times of random walks on regular branched networks*](https://arxiv.org/abs/1805.10284), equation (11), give the general variance relation. Their global first passage convention counts a positive return when starting at the target, so its mean is $h_v+\pi_v\mu=h_v+1$. This convention matters. Consequently

$$\operatorname{Var}(T_v^+)=2\mu h_v+\mu-\mu^2.$$

For an independent view, [*Hitting times and resistance distances of q-triangulation graphs*](https://arxiv.org/abs/1808.01025), Theorem 1, recalls the standard spectral hitting-time formula on a general connected graph. Averaging its source over stationarity cancels the cross terms by orthogonality to the top eigenvector. With orthonormal eigenvectors u of the symmetric normalized adjacency matrix and corresponding eigenvalues $1=\lambda_1>\lambda_2\ge\cdots$, this gives

$$h_v=\mu\sum_{k=2}^n\frac{u_k(v)^2}{1-\lambda_k}.$$

Equivalently let $R_{xy}$ denote effective resistance, $W_v=\sum_x d_xR_{xv}$. Equations (A1) and (A2) in Peng et al. give $H_{xv}=mR_{xv}+(W_v-W_x)/2$ for distinct vertices, and both sides vanish at equality under our zero-hitting convention. Summing gives

$$h_v=W_v-\frac{1}{4m}\sum_x d_x W_x.$$

The weighted centrality convention also appears in [*Further results on the expected hitting time, the cover cost and the related invariants of graphs*](https://arxiv.org/abs/1707.02002), before Theorem 1.1. Its bibliography points to Tetali, *Random walks and effective resistance of networks* (1991). The latter citation was checked bibliographically only.

**Consequence.** Within a matched degree sequence and target degree, $\mu$ is constant. The proposed variance gap is exactly $2\mu$ times the difference in the graph-centered resistance quantity above. Raw unweighted centrality is not the expression in this theorem. The graph-wide centering term must be retained when comparing different graphs. Thus a spectral or centered-resistance rival predicts every value exactly. The identities alone do not characterize which graphs maximize the gap at arbitrary order.

## Search ledger and limits

All searches ran 2026-12-28 UTC. The three linked preprint PDFs were inspected at the indicated equations. arXiv API queries used conjunctions of quoted terms with first-page screening.

- `first return time` + `variance` + `networks`, and `return time` + `variance` + `random walks` led to Peng et al. `hitting time` + `resistance distance` and `resistance centrality` + `hitting times` led to the other two papers. Also screened `first return` + `spectral` + `graphs`, `return times` + `regular graphs`, and `Kemeny` + `return time`.
- `return time` + `degree sequence`, `Kemeny` + `degree sequence` and `hitting times` + `degree sequence` yielded no clear extremal matching result. Europe PMC search `"first return time" AND "variance" AND "random walk"` was tangential. OpenAlex returned 429. Berkeley's online random walk book PDFs had unreadable text extraction.
- [NetworkX Graph Atlas](https://networkx.org/documentation/stable/reference/generated/networkx.generators.atlas.graph_atlas_g.html) explicitly covers graphs up to seven vertices. [NetworkX resistance_distance](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.distance_measures.resistance_distance.html) supplies a computational baseline. Both documentation pages inspected. No code or datasets imported.
- Google Patents XHR query `"random walk" "return time" "variance"` returned 503. No patent conclusion follows.

**Reopening criterion.** Seek a sharp extremal theorem at arbitrary order for a prescribed nontrivial degree family. A concrete question is whether ordering the branches of a fixed-degree caterpillar admits a provably optimal rearrangement for a distinguished leaf. Screen the equivalent centered weighted transmission problem first. No experiments, software, data, distributions, seeds or uncertainty estimates were generated for this screened route.
