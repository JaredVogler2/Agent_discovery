# Greedy cuts for alternating forward extrema

[AH1 study](../README.md) · [December 28 conjecture](../blocks-plan.md) · [PDF with example](AH1_proof.pdf) · [Reproduction](README.md)

December 30, 2026 · Revised after [internal AI review](../review.md). The [reviewed version](https://github.com/JaredVogler2/Agent_discovery/blob/05a4a34e9f6a4c0e7154514f4ebaf8c4fdb4ca32/projects/AH1/alternating-extrema/proof.md) and [registration](../blocks-plan.md) are preserved. The archived data and theorem statement are unchanged in substance.

## Claim

Let a feasible chain of real variables $T_0,\ldots,T_{n-1}$ have closed interval constraints on its entries, finite closed bounds on each successive increment and finite tight coordinate envelopes. Only consecutive entries are coupled. For a finite sequence of stages use $x_i=sT_i+c_i$, with $s\in\{-1,1\}$ reversing at the next stage. The offsets can vary by stage and site. Assume that each transformed increment interval $[-d_i,u_i]$ strictly contains zero. This is the allowed step interval after applying the sign and offset difference, before imposing the pointwise boxes. The actual steps of a feasible profile need not straddle zero.

At a stage with fixed positive width $w$, a hit at $i$ requires $x_i\le x_j$ for every $i<j\le i+w$ in the weak case, or $x_i<x_j$ throughout in the strict case. Search from $a$ through the common last candidate $H$ with $0\le a\le H$ initially and $H+w<n$ in every stage. Each stage takes the **first** hit. The next search begins one site later. An empty search or a missing hit terminates the scan. For AH1 the three stages use $T+2z$, $-T-3z$, $T+2z$ and widths 8, 4, 8 with weak, strict, weak comparisons.

Let $L,U$ be the lower and upper envelopes in the current coordinates over the original feasible set. Define

$$
M_i=\min_{a\le k\le i}U_k,\qquad F_i=\min_{i<j\le i+w}L_j.
$$

Choose the first $b$ with $M_b\le F_b$ for a weak test or $M_b<F_b$ for a strict test. Repeat from $b+1$ until a cut is missing or the sequence ends.

**Theorem.** Every returned cut is the latest possible first hit of its stage in the ordered scan. A single admissible profile attains all returned cuts and, if a stage has no cut, avoids it through $H$. Thus the whole pattern is forced exactly when every stage has a cut.

## Proof

**Feasible envelopes.** Boxes and inequalities of the form $x_j\le x_i+C$ are closed under coordinatewise minima and maxima. Compactness gives a profile attaining each single bound. Taking their finite minimum or maximum shows that $L$ and $U$ are feasible profiles. A forward projection and backward intersection of intervals computes the tight bounds on a chain.

**Universal upper bounds.** For any profile, take the rightmost actual minimum on $[a,b]$. Its value is at most $M_b$. All later entries through $b$ are strictly higher. Entries beyond $b$ in its window are at least $F_b$. This site therefore qualifies under either tie convention with the corresponding cut inequality. An earlier previous hit only starts this search earlier, so induction gives all deadlines.

**Delay a stage.** Use $\delta=0$ for a strict test. For a weak test let $I$ contain the candidates scanned unsuccessfully before the first cut, or through $H$ if there is no cut. Choose

$$
\delta=\frac{\min\bigl(\{1\}\cup\{d_i:0\le i<n-1\}\cup\{M_i-F_i:i\in I\}\bigr)}{n+1}.
$$

All quantities in this minimum are positive. This uses only the margins of failed comparisons. In integer units it gives exactly $1/(n+1)$, the value used in the original code. Starting at $U_a$, set

$$
v_a=U_a,\quad v_i=\min(U_i,v_{i-1}-\delta)\ (i>a),\quad x_i=\max(L_i,v_i).
$$

Construct through $b$ or, if there is no cut, through the end of the chain. The auxiliary sequence never increases. Both terms defining $v_i$ are at least $v_{i-1}-d_{i-1}$, since $U$ is feasible and $v_{i-1}\le U_{i-1}$. Thus $v$ obeys the increment bounds. The maximum with $L$ preserves them and puts the values inside the boxes. Also $M_i-n\delta\le v_i\le M_i$ by expanding the recurrence.

**Avoid every earlier hit.** For a failed cut at $i$ whose window lies in the constructed part, choose $j$ attaining $F_i$. In a weak stage $L_j=F_i<M_i-n\delta\le v_i$. In a strict stage $L_j=F_i\le M_i=v_i$. The same comparisons hold for $v_j$ against $v_i$. Therefore $x_j<x_i$ or $x_j\le x_i$, respectively. This proves avoidance throughout a stage with no cut.

For an earlier window reaching the cut, one can always use $j=b$. Indeed, if $b>a$, then

$$
L_b<M_{b-1}\ \text{(weak)},\qquad L_b\le M_{b-1}\ \text{(strict)}.
$$

Otherwise $U_b\ge L_b$ would give $M_b=M_{b-1}$. Then $L_b$ and the cut inequality for all later sites through $b+w$ would already give a cut at $b-1$. Thus $L_b\le M_b\le F_b$ and $F_{b-1}=L_b$ because the window at $b-1$ consists of $b$ and a subset of the window at $b$. For every $i<b$ reaching $b$, $M_i\ge M_{b-1}$. In a weak stage the failed margin at $b-1$ alone gives $L_b<M_{b-1}-n\delta\le v_i$, while in a strict stage $L_b\le M_{b-1}\le v_i$. So $j=b$ defeats each such test. No suffix can undo those earlier failures.

**Join consecutive stages.** The last bound and $L_b\le U_b$ imply $L_b\le M_b$, also immediate when $b=a$. Thus $x_b\le M_b$, making $b$ a hit under every feasible continuation. Choose $x_{b+1}=L_{b+1}$. The cut, $x_b\ge L_b$, and feasibility of $L$ imply

$$
0\le L_{b+1}-x_b\le L_{b+1}-L_b\le u_b.
$$

This edge is legal. There are no longer-range feasibility constraints across the join. The next coordinate is $-x$ plus a known offset, so this same physical value of $T_{b+1}$ is exactly the next upper endpoint. The construction can restart. After the last successful stage continue along its lower envelope. If the search horizon is exhausted, no later hit is possible. A nonzero initial start can be reached along the first upper envelope. This completes the induction.

**Cost.** For the three fixed AH1 stages the two envelope passes, cut search and construction use $O(n)$ arithmetic and comparison operations. The scan can track the least failed margin as it goes. This is an operation count, not a bound on the bit complexity of general rational inputs. The implementation recomputes stage arrays and scans each window directly. No uniform linear bound in $n$ alone is claimed for an unbounded number of stages or arbitrary window widths.

## What can be kept when joining?

**Any delayed prefix at this stage.** Suppose a prefix through the cut $b$ has some feasible completion that avoids the current test on $[a,b-1]$. The rightmost minimum in the deadline proof must be at $b$, hence $x_b\le M_b$. With a weak test an earlier tie for the minimum would itself hit, as its suffix past $b$ is at least $F_b\ge M_b$. With a strict test a tie already defeats the earlier test. Thus $b$ defeats all earlier windows reaching it, and earlier windows ending before $b$ cannot change. The same joining inequality works for this prefix. Every feasible continuation preserves this first hit. This argument preserves previous stages when their own cuts were attained. It does not give a license to concatenate arbitrary trajectories, or to preserve earlier decisions made before their deadlines.

**Tight intervals suffice for these deadlines.** Replace the coupled feasible set by the product of its tight coordinate intervals in $T$. The product has the same envelopes in every stage. It too satisfies the theorem by taking redundant finite step bounds large enough for all boxes and offsets. Therefore the forced prefix and jointly latest indices agree for the two models. The constructed trajectory for the original model still has to obey its edges.

This equality does not extend to pattern existence. Take boxes $\{2\},[1,2],[0,1],\{0\}$, unit step caps, $H=2$, and width-one tests on $T,-T,T$ with weak, strict, weak comparisons. The bounds are tight, witnessed by $(2,1,0,0)$ and $(2,2,1,0)$. Completing all three stages would force $T_1=2$ and $T_2=0$, which violates the middle cap. The product allows $(2,2,0,0)$. Neither model forces a first hit, as $(2,1.5,0.5,0)$ shows. See the [exact control](../review/prefix_check.py).

## Counterexamples outside the assumptions

1. **Same sign twice.** Use boxes $\{0\},[-1,1],[0,2],\{1\}$, absolute increments at most one, two weak minimum tests, $w=1$ and $H=2$. The cuts return only 1 because $U_2=2>L_3=1$. Yet if $T_1\ge0$, site 0 hits and avoiding both remaining sites would require $T_1>T_2>1$. If $T_1<0$, site 1 hits and $T_2\le T_1+1<1$ forces site 2. The profile $(0,-1,0,1)$ attains the latest pair $(1,2)$.
2. **No downward motion.** With two $[0,1]$ boxes, increment in $[0,1]$ and one weak width-one test, site 0 always qualifies. The proposed cut fails because $U_0=1>L_1=0$.
3. **Correct separate maxima, impossible pair.** Take boxes $\{0\},[-1,1],[0,2],\{1\},\{2\},\{2\}$, unit step caps and $H=3$. Test $T$ twice with width two, first weak and then strict. The cuts are $(1,3)$. The first hit is 1 exactly when $T_1<0$, forcing $T_2\le T_1+1<1$ and hence the next hit at 2. But $(0,1,1,1,2,2)$ gives $(0,3)$ and $(0,-1,0,1,2,2)$ gives $(1,2)$. Both separate maxima are sharp while the pair is impossible. The [exact enumeration](../review/stress/output.txt) lists all four attainable tuples.

The [mathematical review](../review/math.md) gives further examples with a forced descent and an endpoint-only comparison. These controls defeat unrestricted extensions. They do not show that every individual hypothesis is necessary.

## Prior art and publication scope

The targeted December 30 search covered interval uncertainty and extrema, ordered extremal events in noisy time series, imprecise terrains and temporal difference constraints. [Villaverde and Kreinovich (1993)](https://www.reliable-computing.org/archive/reliable-computing-journal/1993/interval-computations-1993-4-pp-176-194.pdf) already use running extrema and assemble a continuous function with prescribed alternating extrema. For width one, avoiding a strict minimum reduces to nonincreasing feasibility. The general idea of alternating or joining extrema has a clear precedent.

Related work includes [guaranteed extrema on undirected graphs](https://www.cs.utep.edu/vladik/2012/tr12-05.pdf), [ordered intervals for extrema via merge trees](https://doi.org/10.1007/s00285-020-01471-4) and [temporal constraint networks](https://doi.org/10.1016/0004-3702%2891%2990006-6).

**The single-stage cut has a close precedent.** In [Driemel et al. (2013)](https://doi.org/10.20382/jocg.v4i1a3), Definition 6 and Lemma 10 characterize imprecise minima by comparing the minimum internal upper bound with the minimum external lower bound and requiring inclusion minimality. On the graph joining suffix indices at distances 1 through $w$, the external neighbors of $[a,b]$ are exactly $[b+1,b+w]$. The [prior-art review](../review/novelty.md) derives the independent-box deadline rule for both tie conventions and compares [Meyer’s graph flooding](https://arxiv.org/abs/1305.5756).

The narrower candidate contribution is the explicit chain construction and its composition across changing signed offsets, giving all latest hits and any missing next stage on one profile. The prior results make the originality of even this combination a substantive review question. This internal assessment does not establish priority or publication readiness.
