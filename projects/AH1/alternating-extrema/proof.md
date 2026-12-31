# Greedy cuts for alternating forward extrema

[AH1 study](../README.md) · [December 28 conjecture](../blocks-plan.md) · [PDF with example](AH1_proof.pdf) · [Reproduction](README.md)

December 30, 2026 · Constructive proof submitted for review. This follow-up uses the previously archived panel.

## Claim

Let a feasible chain of real variables $T_0,\ldots,T_{n-1}$ have closed interval constraints on its entries, finite closed bounds on each successive increment and finite tight coordinate envelopes. In each stage use $x_i=sT_i+c_i$, with $s\in\{-1,1\}$ reversing at the next stage. The offsets can vary by stage and site. Assume that each transformed increment interval $[-d_i,u_i]$ strictly contains zero.

At a stage with fixed positive width $w$, a hit at $i$ requires $x_i\le x_j$ for every $i<j\le i+w$ in the weak case, or $x_i<x_j$ throughout in the strict case. Search from $a$ through the common last candidate $H$ with complete windows. After a hit, the next search begins one site later. For AH1 the three stages use $T+2z$, $-T-3z$, $T+2z$ and widths 8, 4, 8 with weak, strict, weak comparisons.

Let $L,U$ be the lower and upper envelopes in the current coordinates over the original feasible set. Define

$$
M_i=\min_{a\le k\le i}U_k,\qquad F_i=\min_{i<j\le i+w}L_j.
$$

Choose the first $b$ with $M_b\le F_b$ for a weak test or $M_b<F_b$ for a strict test. Repeat from $b+1$ until a cut is missing or the sequence ends.

**Theorem.** Every returned cut is the latest possible first hit of its stage in the ordered scan. A single admissible profile attains all returned cuts and, if a stage has no cut, avoids it through $H$. Thus the whole pattern is forced exactly when every stage has a cut.

## Proof

**Feasible envelopes.** Boxes and inequalities of the form $x_j\le x_i+C$ are closed under coordinatewise minima and maxima. Compactness gives a profile attaining each single bound. Taking their finite minimum or maximum shows that $L$ and $U$ are feasible profiles. A forward projection and backward intersection of intervals computes the tight bounds on a chain.

**Universal upper bounds.** For any profile, take the rightmost actual minimum on $[a,b]$. Its value is at most $M_b$. All later entries through $b$ are strictly higher. Entries beyond $b$ in its window are at least $F_b$. This site therefore qualifies under either tie convention with the corresponding cut inequality. An earlier previous hit only starts this search earlier, so induction gives all deadlines.

**Delay a stage.** Use $\delta=0$ for a strict test. For a weak test choose $\delta>0$ smaller than every $d_i$ with $n\delta$ smaller than every positive difference $U_k-L_j$ in the stage. Ignore empty sets of restrictions. Starting at $U_a$, set

$$
v_a=U_a,\quad v_i=\min(U_i,v_{i-1}-\delta)\ (i>a),\quad x_i=\max(L_i,v_i).
$$

Construct through $b$ or, if there is no cut, through the end of the chain. The auxiliary sequence never increases. Both terms defining $v_i$ are at least $v_{i-1}-d_{i-1}$, since $U$ is feasible and $v_{i-1}\le U_{i-1}$. Thus $v$ obeys the increment bounds. The maximum with $L$ preserves them and puts the values inside the boxes. Also $M_i-n\delta\le v_i\le M_i$ by expanding the recurrence.

**Avoid every earlier hit.** For any failed cut at $i$, some $j$ in the window has $L_j<M_i$ in the weak case or $L_j\le M_i$ in the strict case. If the whole window has been constructed, the choice of $\delta$ gives $L_j<v_i$ or $L_j\le v_i$, respectively. The same comparisons hold for $v_j$ against $v_i$. Therefore $x_j<x_i$ or $x_j\le x_i$, respectively. This proves avoidance throughout a stage with no cut.

For an earlier window reaching the cut, one can always use $j=b$. Indeed, if $b>a$, then

$$
L_b<M_{b-1}\ \text{(weak)},\qquad L_b\le M_{b-1}\ \text{(strict)}.
$$

Otherwise $U_b\ge L_b$ would give $M_b=M_{b-1}$. Then $L_b$ and the cut inequality for all later sites through $b+w$ would already give a cut at $b-1$. Since $M_i\ge M_{b-1}$ for $i<b$, the preceding argument applies with $j=b$. No suffix can undo those earlier failures.

**Join consecutive stages.** The last bound and $L_b\le U_b$ imply $L_b\le M_b$, also immediate when $b=a$. Thus $x_b\le M_b$, making $b$ a hit under every feasible continuation. Choose $x_{b+1}=L_{b+1}$. The cut, $x_b\ge L_b$, and feasibility of $L$ imply

$$
0\le L_{b+1}-x_b\le L_{b+1}-L_b\le u_b.
$$

This edge is legal. The next coordinate is $-x$ plus a known offset, so this same physical value of $T_{b+1}$ is exactly the next upper endpoint. The construction can restart. After the last successful stage continue along its lower envelope. If the search horizon is exhausted, no later hit is possible. A nonzero initial start can be reached along the first upper envelope. This completes the induction.

For the fixed AH1 widths and three transforms the two envelope passes, search and construction use linear time in the grid length. The theorem concerns necessity and latest hits. It leaves earliest hits, endpoint-only restarts and classification of ambiguous versus impossible completions open.

## Counterexamples outside the assumptions

1. **Same sign twice.** Use boxes $\{0\},[-1,1],[0,2],\{1\}$, absolute increments at most one, two weak minimum tests, $w=1$ and $H=2$. The cuts return only 1 because $U_2=2>L_3=1$. Yet if $T_1\ge0$, site 0 hits and avoiding both remaining sites would require $T_1>T_2>1$. If $T_1<0$, site 1 hits and $T_2\le T_1+1<1$ forces site 2. The profile $(0,-1,0,1)$ attains the latest pair $(1,2)$.
2. **No downward motion.** With two $[0,1]$ boxes, increment in $[0,1]$ and one weak width-one test, site 0 always qualifies. The proposed cut fails because $U_0=1>L_1=0$.

These controls defeat unrestricted extensions. They do not show that every individual hypothesis is necessary.

## Prior art and publication scope

The targeted December 30 search covered interval uncertainty and extrema, ordered extremal events in noisy time series, imprecise terrains and temporal difference constraints. [Villaverde and Kreinovich (1993)](https://www.reliable-computing.org/archive/reliable-computing-journal/1993/interval-computations-1993-4-pp-176-194.pdf) already use running extrema and assemble a continuous function with prescribed alternating extrema. For width one, avoiding a strict minimum reduces to nonincreasing feasibility. The general idea of alternating or joining extrema has a clear precedent.

Related work includes [guaranteed extrema on undirected graphs](https://www.cs.utep.edu/vladik/2012/tr12-05.pdf), [ordered intervals for extrema via merge trees](https://doi.org/10.1007/s00285-020-01471-4) and [temporal constraint networks](https://doi.org/10.1016/0004-3702%2891%2990006-6). The narrower candidate contribution is simultaneous sharp first-hit deadlines for directed forward windows with edge constraints, stage-dependent offsets and mixed tie conventions. A short methods paper is plausible if further review confirms the distinction. This search does not establish priority, peer review or patentability.
