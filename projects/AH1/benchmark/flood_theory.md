# What flooding gives, and what the ordered scan adds

The one-stage deadline follows by specializing graph flooding. The step that makes the deadlines jointly attainable is a boundary condition. A delayed scan ending at its deadline permits a fresh start at the next upper envelope after reversal. Independently computed highest floodings can violate the edge between stages.

## Relation to prior results

[Driemel, Haverkort, Löffler and Silveira](https://doi.org/10.20382/jocg.v4i1a3), [preprint §5.1, Definition 5 and Lemma 8](https://arxiv.org/pdf/1111.1651#page=21), characterize the inclusion-minimal sets guaranteed to contain a minimum plateau under independent intervals. [Meyer, slides 22–24, 45, 47 and 50](https://arxiv.org/pdf/1305.5756), defines flooding on a node-weighted graph, describes the highest flooding below a ceiling and uses ceilings fixed at markers.

For fixed width, the [earlier reduction](../review/novelty.md) works as follows. In the suffix graph with edges of lengths 1 through $w$, a first strict forward hit $i$ is the rightmost minimum through $i$. Otherwise the earlier rightmost minimum would already hit. Its equal-level component is a whole minimum plateau because the next $w$ sites are higher. Conversely a plateau's rightmost vertex hits if it is a candidate. In the highest flooding below $U$, a minimum plateau touches $U$ and its exterior neighbors sit on $L$. Thus its rightmost site gives a strict cut. This route needs the suffix graph, including all sites beyond the horizon used in windows. Adjacent caps are inherited from the feasible floor whenever zero is allowed. The tilt for weak tests only needs to transfer an avoiding profile back to the original coordinates.

The following alternative derivation uses Meyer's marker construction. The closed form, its interpretation as a least avoiding profile, and the boundary calculations below are deductions here. Their historical priority is undetermined.

## The least profile avoiding strict hits

Work in a single stage's coordinates with tight feasible envelopes $L,U$, increments in $[-d_i,u_i]$ and $d_i,u_i>0$. Allow complete forward windows $[i+1,e_i]$ with nondecreasing right ends $e_i$ and $i<e_i<n$. Fixed width gives $e_i=i+w$. Write

$$
F_k=\min_{k<j\le e_k}L_j,\qquad M_k=\min_{a\le j\le k}U_j,\qquad
D_i=\sum_{h=a}^{i-1}d_h.
$$

To avoid all strict hits on $[a,t]$, set

$$
W_i=\max\left(L_i,\max_{i\le k\le t} F_k\right)\quad(i\ge a),
$$

using $-\infty$ for an empty maximum. In particular $W_i=L_i$ beyond $t$.

**Least avoider.** Every avoiding profile above $L$ dominates $W$. From any $i\le k\le t$, repeatedly jump to a later window entry of no greater value until first crossing $k$. The landing site belongs to $[k+1,e_k]$ by monotonicity, so $x_i\ge F_k$. Conversely, a minimizer $j$ of $F_i$ has $W_j\le W_i$ by the suffix maximum formula. Thus $W$ avoids all required hits.

**Highest flooding.** Use vertices $a,\ldots,n-1$. Join $i$ to every site in its forward window for $a\le i\le t$, with undirected edges. Mark every site after $t$ by fixing its ceiling at $L_i$, and leave the other ceilings infinite. For any edge $i<j$, a rise $W_j>W_i$ requires $W_j=L_j$. A drop $W_i>W_j$ requires $W_i=L_i$ because $F_k\le L_j$ whenever $i\le k<j$ and $k\le t$, and later terms already enter $W_j$. Thus $W$ is a flooding. For any flooding $h$ under these marker ceilings, backward induction gives $h_i\le W_i$. Choose the same minimizing $j$ and use $h_i\le\max(L_i,h_j)\le W_i$. This proves maximality. In particular, the marker flooding may differ from the highest flooding under the original $U$.

**Feasibility.** For each unequal adjacent pair, the higher value is on its floor. The absolute change in that direction therefore cannot exceed the corresponding floor change. Equal steps are legal. Past $t$ the floor itself applies. Finally $W\le U$ exactly when $M_k\ge F_k$ for all $a\le k\le t$, by exchanging the two finite quantifiers. This proves the strict deadline criterion without invoking a separate plateau theorem.

## Exact boundary values

Write $v\succeq_* z$ for $v\ge z$ with **strict hits** and $v>z$ with **weak hits**. This convention describes avoidance. Pin $x_a=p\in[L_a,U_a]$. A suffix avoiding through $t$ exists exactly when

$$
\min(p,M_k)\succeq_* F_k\qquad(a\le k\le t). \tag{1}
$$

Necessity follows from the crossing argument with nonincreasing or strictly decreasing jumps. For strict hits, the least suffix with this pin is

$$
Y_i=\max(W_i,p-D_i).
$$

Indeed $W_a\le p$, the descending term obeys the step bounds and is at most $U_i$ by feasibility of $U$. Taking the maximum preserves the bounds and each selected comparison partner. Every pinned feasible suffix dominates the descending term.

For weak hits, tilt both bounds by $+\epsilon(i-a)$ and transform each step interval by adding $\epsilon$. Choose $0<\epsilon<\min_i d_i$ with $n\epsilon$ smaller than every positive margin $\min(p,M_k)-F_k$ in (1). The tilted strict avoidance criterion holds since its left side can only increase and its right side rises by less than $n\epsilon$. Undo the tilt on the pinned strict avoider. Every selected partner is now strictly lower. For either tie rule, the resulting witness equals $\max(L_i,p-D_i)$ for $i>t$. A weak-hit avoider need not have a least element.

**Exact exit interval.** Let $P\subseteq[L_a,U_a]$ be a nonempty interval of allowed starts and let $b$ be the first index through which no $p\in P$ satisfies (1). For a start $p\in P$ satisfying (1) through $b-1$, the possible first-hit values $r=x_b$ while delaying to $b$ are exactly $r=p$ if $b=a$. Otherwise they satisfy

$$
\max(L_b,p-D_b)\le r\le U_b,\qquad \min(p,M_{b-1})\succeq_* r. \tag{2}
$$

For every $p\in P$ one has $\min(p,M_b)< F_b$ for strict hits or $\min(p,M_b)\le F_b$ for weak hits. Indeed, an earlier feasible start and any start passing the last inequality could be combined by taking their larger value, contradicting failure at $b$. Thus the rightmost minimum through $b$ must hit, and delay forces that minimum to be $b$. An earlier tie would itself hit in the weak case. This proves (2), including the ordinary step and box bounds.

For sufficiency, construct the pinned witness through $t=b-1$ as above. Its value at $b$ equals the lower endpoint in (2). On $[a,b]$ take its maximum with $r+\delta(b-i)$. Use $\delta=0$ for strict hits. For weak hits choose $\delta>0$ below each downward allowance and with $n\delta<\min(p,M_{b-1})-r$. The added sequence respects the steps, stays under the ceilings and preserves the pin. Every earlier failure with a comparison partner through $b$ is retained. For a window extending beyond $b$, the original delayed witness already had its minimum at $b$, uniquely for weak hits, so $b$ itself was a valid partner. It remains one after taking the maximum. The modified $r$ is at most $\min(p,M_b)$ and therefore hits under every feasible continuation. When $b=a$ the same last assertion follows immediately.

## The reset and its limits

For every such delayed prefix, $L_b\le r\le L_{b+1}$. Hence

$$
0\le L_{b+1}-r\le L_{b+1}-L_b\le u_b.
$$

After a sign reversal the physical value corresponding to $L_{b+1}$ is exactly the next upper endpoint, regardless of the offsets. This start maximizes the left side of (1). Earlier failures and the hit at $b$ persist under every legal continuation. Repeating gives a single witness through the first missing stage. The ordinary upper bounds follow on every profile because starting a search earlier cannot push its first hit later.

**Raw concatenation can fail.** Take unit step caps, boxes $\{0\},[0,1],[1,2],\{2\},\{1\}$, horizon 3 and two strict width-one stages on $T,-T$. The tight floor and ceiling are $(0,0,1,2,1)$ and $(0,1,2,2,1)$. The highest flooding below the original ceiling in stage one is $(0,0,1,2,1)$, with first hit 1. The second suffix in $-T$ has highest flooding $(-2,-2,-1)$, with first hit 3. In both cases adjacent equal floors force equal flooded levels. Concatenating in $T$ gives $(0,0,2,2,1)$, violating the middle cap. Resetting $T_2=1$ gives a feasible profile with both deadlines.

## Exploratory consequence for arbitrary signs

An exact **lexicographically latest** scan can retain the interval $P$ of starts compatible with all previous deadlines. Initially use the full tight interval. At each stage stop at the first $b$ for which (1) leaves no start. If no such $b$ exists, an admissible start and the pinned witness avoid that stage entirely. Here a missing hit is ordered after all finite hits.

At $b$, let $Q$ be the starts satisfying (1) through $b-1$. For $b>a$ the exit interval $B$ consists of $r\in[L_b,U_b]$ satisfying $M_{b-1}\succeq_* r$ and

$$
Q\cap(-\infty,r+D_b]\cap J_r\ne\varnothing,\qquad
J_r=\begin{cases}[r,\infty)&\text{strict hits},\\(r,\infty)&\text{weak hits}.\end{cases}
$$

Equivalently, intersect the box and the $M_{b-1}$ condition with $r\ge\inf Q-D_b$ and $r\le\sup Q$. Equality on the lower bound requires $\inf Q\in Q$. Equality on the upper bound requires strict hits and $\sup Q\in Q$. These rules follow by interval intersection since $D_b>0$. When $b=a$, take $B=Q=P$.

Pass $(B+[-d_b,u_b])\cap[L_{b+1},U_{b+1}]$ to the next coordinates by the affine sign and offset change. Adding a closed interval preserves the corresponding endpoint inclusion flags. Reflection swaps them. Every represented pair has a feasible prefix by (2), and every retained next value permits a feasible suffix by tightness and the chain property. Thus this projection is exact. With arbitrary signs the construction optimizes only after fixing all earlier deadlines. A schedule starting earlier can have a later subsequent hit or miss it entirely. The original alternating result avoids this distinction because the reset always restores the next upper endpoint.

**Separation from forcedness.** Take boxes $\{0\},[-3,3],[0,6],\{3\}$, step caps 3, horizon 2 and two weak width-one tests on $T$ and $T+(0,2,0,0)$. Delaying the first hit to 1 requires $T_1<0$, which forces $T_2<3$. Thus the lexicographically latest report is $(1,2)$, attained by $(0,-1,0,3)$. Yet $(0,3,4,3)$ hits at 0 and then avoids both later tests.

**Check.** From the AH1 directory run `python3 benchmark/lex_check.py`. The [script](lex_check.py) applies independent random sign flips to complete affine stages from the [exact enumeration suite](../review/stress/check.py). It compares both the full interval projection and the one-endpoint version below with every attainable report, ranking a missing stage last. The enumeration oracle supplies the exact rational witness for replay. Neither scan implements backtracking to construct this witness. The [recorded run](lex_results.json) found zero mismatches in 2,500 cases. Of these, 2,137 had neighboring stages with the same sign, 34 differed from the unconditional cut scan and eight admitted some report shorter than the lexicographically latest one. The fixed example above is a separate control. These finite tests use a fixed width within each stage.

## Only an upper endpoint is needed for the dates

This simplification emerged in a second reading of the interval proof. Suppose we seek the lexicographic dates alone. Carry $h=\sup P$ and one bit saying whether $h$ is attained. Compare upper bounds as pairs, ranking an open end below a closed end at the same value. A minimum at a tie therefore keeps the stricter bound. Ordinary ceilings are closed.

1. At candidate $k$ let $A_k$ be the smaller of $h$ and $M_k$, carrying that flag. A strict hit can be avoided at this step as long as $A_k>F_k$, or $A_k=F_k$ with the upper endpoint attained. A weak hit requires $A_k>F_k$ for avoidance. Use the first failed check. Each successful comparison only trims the bottom of the surviving start interval, leaving its supremum and flag unchanged.
2. For $b=a$, the exit supremum and flag are those of $P$. For $b>a$, take the upper bound $A_{b-1}$, force it open in the weak case, then intersect with the closed upper bound $U_b$. This gives the upper endpoint $R$ of $B$ with its exact flag. The lower constraints from (2) cannot further change the upper endpoint of this nonempty interval.
3. Every exit $r$ reaches the same next value $L_{b+1}$, by the join inequality. So the next possible starts in the **old** coordinates range from the attained $L_{b+1}$ up to $\min(U_{b+1},R+u_b)$, with the upper flag given by intersection. A repeated sign carries this upper bound and flag forward after adding the offset difference. A reversal sends the attained lower bound to the new attained upper bound and discards all previous boundary information.

This is one endpoint and one bit **between stages** in addition to the tight envelopes and window data. The [implementation](lex_check.py) uses direct window scans. For a stage with nondecreasing window ends, a monotone deque computes the $F_k$ in linear time in the suffix length, since each examined site enters once and leaves at most once. This gives an $O(Kn)$ arithmetic bound for $K$ stages on $n$ sites, including explicit stage data. Reconstruction can retain the full intervals and trace compatible exits and starts backwards using (2) and the connecting edge.

## A sharp condition for irregular windows

**Scope.** Fix a candidate interval and nonempty complete contiguous windows $[i+1,e_i]$ with $i<e_i<n$. Under the chain and transformed step hypotheses above, the single-stage cut rule with $F_i$ from these windows is universally correct for all feasible inputs and all starts in that interval **if and only if the right endpoints are nondecreasing**. This holds separately for each tie rule. When each stage satisfies the condition, the alternating joint theorem and the arbitrary-sign conditional scan both extend. A drop need not cause an error on a particular input or at a stage never reached.

**Sufficiency.** Through any candidate $t$, (1) with $p=U_a$ constructs an avoiding profile exactly while all cut tests fail. A prefix before $a$ can follow $U$. At the first cut $b$, take the rightmost minimum on $[a,b]$. Any later site in its window past $b$ is at most $e_b$ in index, hence at least $F_b$ in value. The minimum hits. Equations (1) and (2) and the join argument use only contiguity, monotone right endpoints and the chain assumptions. This proves both the sharp deadline and its stated composition.

**Necessity.** At a drop $e_i>e_{i+1}$, start at $i$. Fix all boxes to singleton values in stage coordinates. Take $x_i=0$, $x_{i+1}=2$, $x_{e_i}=-1$ and all other sites equal to 1. Use step bounds $[-3,3]$ and zero offsets. Since $e_{i+1}\ge i+2$, both candidates miss under either tie rule. The running ceiling minimum is 0 at both sites, whereas $F_i=-1$ and $F_{i+1}=1$. The rule incorrectly promises a hit by $i+1$.

These two additions are exploratory. The [boundary tests](boundary.py) check every schedule on five candidates with six sites. For each of the 42 nondecreasing schedules they check all ternary fixed profiles, all starts and both tie rules (306,180 comparisons). Each of the other 78 schedules has a constructed failure at a drop. They also check 7,874 distinct within-case start pins in 3,000 seeded chains against exact real difference constraints, including 736 delayed exits with an open upper endpoint. See the [results](boundary_results.json). The finite schedule enumeration covers singleton boxes. The proof supplies the general case.
