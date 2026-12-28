# H2 • Cyclic storage bounds and algorithms

## Feasibility

In bin i of duration $T_i$ let external power into storage satisfy $-D_i\le p(t)\le C_i$ for positive caps. We know the integral $A_i$ of p. Let $U_i$ and $V_i$ integrate the positive and negative parts respectively, both nonnegative. Stored energy changes at $a p(t)$ when charging and $b p(t)$ when discharging, $0<a\le b$. These coefficients may use scaled internal energy units. Round-trip efficiency is $a/b$. With $\lambda=b-a$ the net bin change is $bA_i-\lambda U_i$.

Because $V_i=U_i-A_i$, the time needed satisfies $U_i/C_i+V_i/D_i\le T_i$. Hence

$$L_i=\max(0,A_i)\le U_i\le H_i=\frac{C_i(D_i T_i+A_i)}{C_i+D_i}.$$

Conversely, charge at cap, discharge at cap and idle for the remaining time to realize any such choice. Their order is free. For discrete unit ticks at power −1, 0 or 1 with integer bin lengths and energies, floor the upper bound and use integer gross flows.

Reject empty intervals. A closed storage trajectory requires zero summed change. For $\lambda>0$ this fixes $K=\sum U_i=b\sum A_i/\lambda$. It must lie in $[\sum L_i,\sum H_i]$ and be integral in the discrete case. These tests suffice because sums of intervals fill the sum interval, including every integer for integer intervals. For $\lambda=0$ require $\sum A_i=0$. We can then choose $K=\sum H_i$ when maximizing range as justified below.

## Two initial-state conventions

For cumulative change $s(t)$ starting at zero, the least capacity for a known trace is $\max s-\min s$, attained with initial charge $-\min s$. Let $M$ maximize this range across feasible traces. Combining the largest peak and smallest trough independently instead gives $J=\sup\max s-\inf\min s$, precisely the capacity needed for one common initial charge across all traces. Since every trace includes zero, $M\le J\le 2M$. The factor two is sharp. In a single bin choose positive U and V with $aU=bV$ and sufficient time. Each sign can go first in separate realizations, while total positive rise bounds the range of every trace. With losses the bin integral fixes U. In the ideal case use the maximum gross charge.

## Exact maximum over circular intervals

A closed trace has range equal to its largest rise on an oriented circular interval. Fix gross flows. For start and end in distinct bins, any such rise includes every strict interior bin I, parts of the two boundary bins B and no exterior bins. Its largest value is

$$a\sum_{i\in B}U_i+\sum_{i\in I}(bA_i-\lambda U_i).$$

A partial bin can contribute at most its total charge increment. A suffix including all charge and no discharge is achieved by charging last. A prefix works by charging first. These orders can coexist. For endpoints in one bin, an interval inside it can include all charge. A wrapping interval can instead include all other bins and all charge in this bin by excluding its contiguous discharge block. Thus use the same expression with B a singleton and I either empty or the entire complement. The wrapping score is $bV_i$ by closure. The constructions allow zero contributions or endpoints exactly on bin edges.

Write $r_i=H_i-L_i$, $S=K-\sum L_i$, $F=\sum H_i-K$ and $r_X=\sum_{i\in X}r_i$. Starting at $L_i$, extra gross charge earns $a$ on B, zero outside and $-\lambda$ on I. Moving charge toward available higher rewards never decreases the objective. Allocate S first to B, then to the exterior, then to I. Exactly $\min(S,r_B)$ can go on B and the unavoidable extra on I is $\max(0,r_I-F)$. The sharp score is

$$a\left(\sum_{i\in B}L_i+\min(S,r_B)\right)+\sum_{i\in I}(bA_i-\lambda L_i)-\lambda\max(0,r_I-F).$$

Integer rooms and surplus give the identical result for unit ticks. Without loss only the boundary rewards matter, so filling every room is optimal. Maximizing scores via doubled prefix sums costs $O(n^2)$ arithmetic and $O(n)$ storage.

For fixed gross flows an optimal order has at most one charge and one discharge block per bin. For fixed order the range is a maximum of linear differences, hence convex on the gross-flow box cut by closure. A maximum occurs at a vertex. With one equality at most one interval coordinate can be strictly interior at a vertex, since two allow compensating perturbations. This justifies checking every vertex and order in small continuous designs independently of the priority rule.

## Faster scan

Use prefixes $E[t]=\sum_{k<t}(bA_k-\lambda L_k)$ and $R[t]=\sum_{k<t}r_k$ on a doubled sequence. For ending bin $j=n,\ldots,2n-1$ consider starts $j-n+1\le i<j$. For same-bin candidates check $aU_i$ and $b(U_i-A_i)$ separately at $U_i=L_i+\min(S,r_i)$. With $h$ one when $R[i+1]<R[j]-F$ and zero otherwise, each distinct-endpoint score becomes

$$aL_j+E[j]-h\lambda(R[j]-F) + X_i + a\min(S,r_i+r_j),$$

$$X_i=aL_i-E[i+1]+h\lambda R[i+1].$$

For each h maintain maxima of $X_i+a r_i$ and $X_i$ in a segment tree keyed by $(r_i,i)$. Query the first for $r_i<S-r_j$ and the second for the complement, adding $a r_j$ or $a S$ respectively. Add the common terms for this h and keep the maximum. The window advances one position per query. The threshold $R[j]-F$ never decreases, so an active start moves from h=0 to h=1 at most once. Insertions, transfers and deletions therefore total $O(n)$. Both trees require $O(n)$ storage and $O(n\log n)$ arithmetic and comparisons including sorting. This is an operation count, not a bound on bit complexity or a runtime measurement.
