# AH1 · Independent assessment of originality and publication fit

31 December 2026 UTC · Initial editorial assessment, without external peer review

The [later synthesis](README.md#publication-assessment) records the reviewer’s updated assessment after the boundary arguments were developed.

**Recommendation — revise before journal submission.** The result merits a short algorithms paper if the authors can establish a useful boundary for when the construction works. I would circulate the current proof as a technical note. My chief concern is how little may remain once two older constructions are combined. One supplies the cut criterion for a single stage. Another already alternates essentially these cuts in a substantive special case. A faster implementation alone would leave this objection unanswered.

I compared the [original conjecture](https://github.com/JaredVogler2/Agent_discovery/blob/7ea940a65325792db4e5f936a1c51186dd73314a/projects/AH1/blocks-plan.md), [revised proof](https://github.com/JaredVogler2/Agent_discovery/blob/7ea940a65325792db4e5f936a1c51186dd73314a/projects/AH1/alternating-extrema/proof.md) and [earlier literature review](https://github.com/JaredVogler2/Agent_discovery/blob/7ea940a65325792db4e5f936a1c51186dd73314a/projects/AH1/review/novelty.md) at the same revision. The following reductions and examples are my deductions unless expressly attributed.

## The strongest additional precedent

R. Łochowski and R. Ghomrasni, [*The play operator, the truncated variation and the generalisation of the Jordan decomposition*](https://doi.org/10.1002/mma.3077), *Mathematical Methods in the Applied Sciences* (2015), study variation minimization between moving bounds. Their [open manuscript](https://arxiv.org/pdf/1311.6405), Theorem 8, proof, Step 1, pp. 10–11, gives the switch indices. Equation (30), pp. 17–18, gives the recursion for a prescribed starting value. These are different initialization conventions.

Take strict width-one tests on a single transformed series and its negative, alternating. Write $L_i=\psi_i-\beta_i$ and $U_i=\psi_i-\alpha_i$ for the lower and upper envelopes. From start $a$ their upward switch is

$$
I_U(a)=\min\{j\ge a:\min_{a\le k\le j}U_k<L_j\}.
$$

Since $U_j\ge L_j$, the running minimum in a successful comparison can exclude $j$. Thus $I_U(a)=b+1$, where $b$ is the first AH1 cut, provided the switch occurs by $H+1$. Their downward switch $I_D$ exchanges minimum upper bounds for maximum lower bounds and reverses the inequality. They iterate these maps from the switch itself, exactly the next AH1 start. For a prescribed first direction, use the corresponding map first.

Start $p_a=U_a$ and project the previous value onto each successive interval, as in equation (30). Until the first rise this gives the running minimum of $U$. The rise lands at $L_{b+1}$, and the reverse argument applies until the next fall. Even adjacent caps allowing zero survive. Every rise is bounded by the rise of $L$, every fall by the fall of $U$, and both envelopes are feasible. Every profile must rise by that switch because some earlier value is at most the running minimum of $U$ and the new value is strictly larger. Induction now gives the strict width-one deadlines together. The paper's stated objective is total variation. The latest-first-hit interpretation follows by this argument.

**Where the projection fails.** With boxes $\{0\},\{1\},[0,1],\{2\},\{2\}$, absolute step caps 2, $H=2$ and a strict width-two test, projection gives $(0,1,1,2,2)$ and hits at 0. The feasible $(0,1,0,2,2)$ first hits at 2, the latest possible index. The wider window can use a return to the earlier low after an intervening rise.

**A stronger objection.** Even for width $w>1$, in one strict stage temporarily lower each floor at $a<j\le H+1$ to

$$
\ell_j=\min_{j\le k\le j+w-1}L_k.
$$

Keep $U$ unchanged. Projection from $U_a$ stays at the running upper minimum until its first rise, which is again precisely $b+1$. Raising each output back to $\max(L_i,p_i)$ through $b$ recovers AH1's strict construction. At $b+1$ the projection equals $\ell_{b+1}$, so raising it gives $L_{b+1}$. If no cut occurs, use $\min_k L_k$ as the temporary floor beyond $H+1$ and continue. This reduction still requires a proof that raising values respects the caps, that every earlier test misses even across a splice, and that changing coordinates preserves a usable starting endpoint. These are good candidates for the paper's central lemma. Weak tests require separate tie handling.

I checked the last reduction on all 11,600 length-six interval arrays with endpoints in $\{0,1,2\}$ whose two endpoint sequences obey unit step caps. For each width 1 through 5, I used $a=0$ and $H=5-w$, continued on $L$ after a rise, and checked the boxes, steps and agreement of the cut, the first rise minus one and the actual first strict hit, including absence. All 58,000 cases passed. This check covers one strict stage and discretized endpoints.

## What other published work supplies

| Source | Editorial significance |
| --- | --- |
| Driemel et al., [*Flow computations on imprecise terrains*](https://doi.org/10.20382/jocg.v4i1a3) (2013), [Lemma 10](https://upcommons.upc.edu/bitstreams/530cd056-fff7-47db-acee-0cb2a2e65588/download#page=37) | On the suffix graph joining pairs at distance at most $w$, the exterior of a prefix is its forward window. Their criterion for inclusion-minimal imprecise minima gives the strict comparison. The earlier AH1 review explains how to pass between minimal sets and prefixes and handle ties. |
| Meyer and Maragos, [*Nonlinear Scale-Space Representation with Morphological Levelings*](https://doi.org/10.1006/jvci.1999.0447) (2000), §3.5.3, and Meyer, [*The Waterfall Hierarchy on Weighted Graphs*](https://doi.org/10.1007/978-3-319-18720-4_28) (2015), §2.1 | Alternating reconstruction filters and successive graph floodings already compose. They produce transformed images or basin hierarchies. AH1 must leave a chosen prefix intact while certifying first hits on one underlying series. See also Meyer's [slides](https://arxiv.org/pdf/1305.5756), pp. 45–50, for the ceiling argument. |
| Brooks, [*Approximation complexity for piecewise monotone functions and real data*](https://www.academia.edu/89103682/Approximation_complexity_for_piecewise_monotone_functions_and_real_data) (1994), Theorem 5 | A linear scan already splits when approximate monotonicity breaks and chooses extremal partitions. Minimizing segmentation complexity differs from maximizing each first-hit index under changing tests. |
| Comin, Posenato and Rizzi, [*Hyper temporal networks*](https://link.springer.com/article/10.1007/s10601-016-9243-0) (2017), [Definition 2](https://arxiv.org/pdf/1503.03974) | A strict-test miss is $x_i\ge\min_{i<j\le i+w}x_j$, a multi-head constraint. Sign reversal yields the dual orientation. Weak-test misses need strict inequalities. General feasibility can test proposed outcomes. Separate feasibility calls for individual optima leave joint attainment open. |

## Publication decision and benchmark

Lead with **one feasible trajectory attaining all successive worst-case first-hit dates and avoiding the first unforced stage**. Put the width-two example next to the same-sign example from the proof where separate optima cannot coexist. Explain why the first example defeats simple projection and the second defeats independent optimization. The useful invariant is that a prefix attaining the deadline can be retained when the suffix is restarted. Equality with the product of tight intervals applies to these deadlines and the forced prefix. Pattern existence can still depend on the edges.

A sharp characterization of admissible irregular windows would strengthen the note materially. For contiguous windows ending at $r(i)$, test nondecreasing right endpoints. They keep every earlier window crossing a cut within the cut's own right reach. A backward jump exposes the danger. On the fixed sequence $(0,1,1,-1)$ with caps 2, $H=1$, strict tests and $r=(3,2)$, both candidates miss yet the rule returns 1. State the quantifiers on any necessity claim, including whether the search may start at any site.

A useful benchmark would compare the same outputs against an independently encoded exact solver. Check each deadline over unrestricted earlier hits, then ask if all claimed dates and the first missing stage coexist. Replay the witness against the original bounds. Separate decision, full optimization and witness costs. Include setup, seeds, tie-heavy inputs, varying lengths, widths and stage counts, repetitions, hardware, time limits and unfinished cases. Compare against direct scanning and a sliding-minimum implementation for wide windows. The projection above is an appropriate specialized comparator only in its matching subcase.

Agreement increases confidence in implementation. Timing can demonstrate a practical advantage for specified instances and solvers. It cannot establish originality, an asymptotic lower bound, universal solver superiority or the adequacy of physical uncertainty bands. Reused soundings illustrate the method. A field claim needs a separate study.

[Information Processing Letters](https://shop.elsevier.com/journals/information-processing-letters/0020-0190) is a plausible destination for a focused theoretical computing contribution. The publisher generally limits papers to nine printed pages. I would support submission after the paper addresses the play-operator reduction and establishes a sharp scope result or comparably useful independent consequence. If the lift and splice prove routine in a closer source, retain the algorithm as a methods appendix unless another substantive contribution emerges.

## Search record

On 31 December 2026 UTC I searched the public web and arXiv full-text index, inspected the primary texts linked above and compared the outputs and quantifiers. Representative queries follow.

- `"truncated variation" "play operator" time dependent boundaries inputs graph monotone moving upper lower bound steps`
- `"Skorokhod" two time dependent boundaries explicit representation recursive hitting times running minima maxima two reflecting barriers formula`
- `"play operator" "window" "running minimum" delayed switching excursions hysteresis drawdowns durations discrete Parisian drawdowns minima consecutive`
- `morphological "alternating" sequential filtering minima maxima graph reconstructions levelings Meyer flooding composition Lipschitz constraints`
- `"Flow computations on imprecise terrains" Lemma imprecise minima article pdf JoCG 2013`
- `"alternating" "piecewise monotone" "interval" algorithm monotone approximation segments optimal monotone regression ordered "extrema" sup norm minimax time series shape constrained discrete`
- `hyper temporal networks multi head min max atoms temporal constraints complexity negative cycles Comin Rizzi complexity journal`
- `site:sciencedirect.com information processing letters authors short papers algorithms journal aims and scope`

I found no inspected source stating the entire changing-transform, mixed-tie, multi-window theorem. Search coverage and terminology vary across fields. This assessment cannot establish priority.
