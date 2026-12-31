# From a highest flooding to a joint trajectory

The main comparison is between two ways of choosing a trajectory once the feasible chain's tight floor $L$ and ceiling $U$ are known. See the [theorem and notation](../alternating-extrema/proof.md). A deadline is the latest possible index of a stage's first hit. A missing hit is later than every index.

## Ordinary flooding already solves one stage

For fixed width $w$, join all suffix sites at distance at most $w$, including those past the search horizon. Use [Meyer's highest flooding](https://arxiv.org/pdf/1305.5756) under $U$. Equivalently, start a path at any seed $j$ with cost $U_j$, and charge the maximum of that cost and every visited floor. Let $h_i$ be the minimum path cost ending at $i$. This is the heap computation in [compare.py](compare.py). It has three useful properties.

- $L\le h\le U$ by the final vertex and the one-vertex path.
- For neighboring vertices with $h_i>h_j$, extending the path to $j$ gives $h_i\le\max(h_j,L_i)$, so $h_i=L_i$. A difference between adjacent flooded values is therefore bounded in the same direction by the difference between the floor values. The floor is feasible. A flat step is also allowed.
- At a **strict** hit $i$ of $h$, all next $w$ neighbors sit on their floors and exceed $h_i$. No path attaining $h_i$ can enter that block, since every vertex on the path has flood height at most $h_i$. It cannot jump across the block either. Hence its seed lies in $[a,i]$, giving $M_i\le h_i<F_i$. Conversely a cut forces a hit by that site on every profile, by the rightmost minimum argument. Thus the first hit of $h$ is exactly the deadline, including absence.

For a weak test, tilt floors and ceilings by $+\epsilon i$ with $n\epsilon$ smaller than any positive endpoint gap and $\epsilon$ below the downward allowances. The strict tilted cut is the weak original cut. Undoing the tilt turns each witness to a missed strict hit into a strictly lower later partner. At the deadline the original universal upper bound forces the hit. In the integer panel $\epsilon=1/(n+1)$ works. No assertion that the tilt preserves all hits on arbitrary profiles is needed.

The [earlier terrain comparison](../review/novelty.md) reaches the same cut by [Driemel et al., Lemma 8 of the preprint](https://arxiv.org/pdf/1111.1651#page=21). The [marker proof](flood_theory.md) gives a second flooding, equal to the least strict avoider through a specified site. Its implementation uses the cut formula to select the marker boundary, so it shares the mathematical insight being evaluated. The heap method obtains the deadline by scanning the flood itself.

## What still needs proof between stages

At a deadline $b$, the delayed prefix retains a witness against every earlier test regardless of what follows. A window reaching $b$ can use $b$ itself. The hit at $b$ persists too. Every such prefix reaches $L_{b+1}$ across the single connecting edge. Reversal turns this value into the next ceiling $U'_{b+1}$. From that ceiling the next unconditional deadline is still achievable. This works even if the next stage can be avoided entirely. Inductively, starting a search earlier can only move its first hit earlier or leave it unchanged. These facts give the simultaneous **componentwise** maxima, which are stronger than conditional maxima obtained by breaking ties in favor of the first stage.

Two elementary ways to impose that boundary illustrate how little extra machinery is needed.

1. **After flooding**, replace the untilted values by their maximum with $U_a-D_i$, where $D_i$ is the cumulative downward allowance from the new start $a$. The descending sequence stays below $U$ and respects the steps. A maximum with it preserves each earlier failure, since the same later comparison partner still works. This is the timed implementation.
2. **Before flooding**, fix the first box of the suffix to $U_a$ and tighten the suffix. Its upper envelope is still $U$ since this profile already qualifies. Its new lower envelope is $\max(L_i,U_a-D_i)$, feasible by the same maximum argument and minimal by the step bounds. The previous construction shows the first deadline cannot change. Now run an ordinary highest flooding on these conditioned intervals. This version is tested separately in [graph_check.py](graph_check.py).

Both procedures rely on knowing which endpoint is reachable and why declaring a prefix final is safe. This is a reduction to repeated constrained flooding. It leaves little basis for claiming a new flooding algorithm. With a repeated sign the reachable upper endpoint can instead shrink or become open. The [exact exit calculation](flood_theory.md) describes the additional state needed for conditional deadlines.

## Removing the boundary condition

The five-site example in the [proof](flood_theory.md) already shows the problem. Two ordinary floods give the correct deadlines 1 and 3. Joining them gives $(0,0,2,2,1)$, with a step of 2 under a cap of 1. The anchored result $(0,0,1,2,1)$ realizes both deadlines.

The [untimed regression](graph_results.json) counts instances with at least one broken edge when simply concatenating unconditioned highest floods. It also checks the anchored heap, the marker construction and the separately conditioned heap against the original scan and all original inequalities.

| Reused family | Feasible | Broken edge without reset | With all stages forced | Broken among those |
| --- | ---: | ---: | ---: | ---: |
| Small factorial | 3,888 | 0 | 135 | 0 |
| Seeded chains | 1,500 | 211 | 85 | 11 |
| All archive settings including controls | 651 | 173 | 165 | 8 |
| Primary field subset of the archive | 169 | 12 | 24 | 5 |

All three boundary-aware constructions passed on all 6,039 feasible rows. The 57 infeasible archive rows were skipped. The final table row is a subset. The raw comparison is an ablation of a necessary step in this implementation. It measures neither the failure rate of flooding in general nor atmospheric prevalence.

For example, station USM00072357 on 24 January 2026 has primary deadlines $(23,35,49)$ in zero-based grid indices. At edge $35\to36$ the raw change is $-23430/66=-355$ hundredths of a degree, beyond the allowed magnitude 350. Anchoring gives $-22110/66=-335$ with the same deadlines. The JSON lists the twelve primary violations with exact denominators.
