# Snapshot and flow bounds

## Counting convention

Time consists of T calendar months and T+1 stock observations. The left stock of month t is the previous month's snapshot. The right stock is its own snapshot. A vacancy episode begins when a position becomes eligible and ends at its fill or withdrawal. A repost after an interruption begins another episode. Duplicated advertisements for one continuously available position do not multiply capacity. Each fill consumes one episode. Each matched hire has one fill. A matched hire is **hidden** if its episode is absent from both adjacent stocks. Hires without eligible episodes use the unmatched allowance. No part of the model limits newly opening positions, turnover within intervals, or the lifetimes of unfilled episodes.

The sharp accounting model takes matched fills and payroll entries to coincide, with time for events before and after each snapshot as allowed by B. Unlimited right access is an intentionally enlarged timing model. If no days remain after the snapshot, only B=0 represents that literal calendar in a model of end-of-day stocks. Treat the unrestricted case as a conservative relaxation. Let H_t and V_i denote counts. W_i limits withdrawals between snapshots i and i+1. We may use up to B_0 opening positions for late payroll events before the window. Final survivors have no required exit.

## Lemma 1. Which stock histories are possible?

For t=1,...,T let x_t, y_t count left and right uses. A position filled before the right snapshot can use the left stock. One present at the right and filled late uses the right, even if also present at the left. Let y_0 count historical uses. The conditions are

    0 ≤ y_i ≤ B_i,   0 ≤ x_t,    x_t+y_t ≤ H_t
    L_i = max(0,V_i−V_(i+1)−W_i) ≤ y_i+x_(i+1) ≤ V_i   for i<T
    y_T ≤ V_T.

A snapshot position leaving before the next stock must have been filled or withdrawn. The filled ones are exactly the late uses in its own month and early uses in the next. Conversely, starting with V_i, fill y_i late, fill x_(i+1) before the next snapshot and retire the positive part of V_i−y_i−x_(i+1)−V_(i+1). This fits W_i. Carry remaining episodes, opening enough to reach the next stock and choosing the desired y_(i+1) from it. All residual hires can be unmatched within their allowances or supplied by opening and filling ephemeral episodes before their right snapshot in the same month. No extra withdrawals are required. This constructs an actual episode history, including after the last observation. Integer data allow integer histories throughout.

To test feasibility, cover only L_i. At i=0 use up to B_0 first, so the least possible x_1 is max(0,L_0−B_0). If x_i>H_i stop as infeasible. Otherwise the least x_(i+1) is max(0,L_i−min(B_i,H_i−x_i)). Indeed, only residual room in month i can be used before needing month i+1. Increasing x_i cannot improve it. Induction supplies a feasible assignment if the last x_T fits. The historical allowance equivalently reduces L_0 to max(0,L_0−B_0) in the in-window network. Recover y_0 as the least amount needed to reach L_0. It then respects V_0 as well.

## Lemma 2. Why withdrawal caps disappear from the conditional minimum

Connect source to each stock i with capacity V_i. Stock i sends to month i+1 if present (unrestricted) and to month i if present (capacity B_i). Months feed the sink with capacities H_t. An auxiliary node fed by the source with total capacity U can supply unmatched uses to each month up to u_t. Infinite capacities can be set to total hires. Maximize the flow of visible plus unmatched hires. The shortfall is the hidden count.

Stock lower quotas apply to source arcs only, with the initial adjustment above. If feasible, start with a flow meeting quotas. Augment to a maximum in the ordinary network. A simple augmenting path never returns to the source, so each source arc retains at least its starting flow. Thus the unrestricted optimum is attained under the quotas. This argument uses standard maximum-flow theory and integrality. The surprise in the accounting model is that a bound on withdrawals can reject the model yet never tighten the minimum while preserving feasibility. It does not imply that real withdrawals are irrelevant to hiring.

## Proposition 1. Consecutive runs

Take any subset S of months on the sink side of a cut. Months outside S cost their H_t. A stock preceding a month in S costs V_i. If only its own month is in S it costs min(B_i,V_i), otherwise zero. The auxiliary node costs min(U,sum over S of u_t). These are attained by choosing the cheaper side for each such node independently. Hence writing F(d) for

    max over S of the sum over its maximal consecutive runs [l,r] of
         sum from t=l to r of (d_t−V_(t−1)) − min(B_r,V_r),

the sharp hidden count is max(F(H−u), F(H)−U). The empty set scores zero. This follows by subtracting the minimum cut from total hires and commuting two maxima. With no binding global cap use F(H−u). A single total cap uses max(0,F(H)−U).

For linear time keep the best scores with the current month outside or inside S. Postpone the right-end penalty on an open run. Entering or continuing a run adds the current d_t−V_(t−1) to the larger previous score. Leaving pays the postponed penalty. Initialize both scores to zero (a fictitious open run never improves the result). Close any final run. See [model.py](model.py). The pointwise baseline uses the singleton deficits independently and may spend the same stock twice. It is a lower bound because every actual assignment satisfies every singleton bound. For example with two months, stocks (0,1,0), hires (1,1), full timing and no unmatched hires, both singleton deficits vanish but one episode must be hidden. With B=0 all penalties vanish and singleton subtraction is exact.

Under full timing B_t=H_t replace right arc limits by infinity without changing feasible flows, since the month capacity already limits these arcs. For continuous mass and uniform unmatched fraction q, zero hidden is possible exactly when every run has (1−q) sum H ≤ sum of all incident stocks. Thus the critical q is the maximum positive relative shortfall over runs with positive hires, or zero if none. This diagnostic scans all runs in quadratic time.

## Proposition 2. Variable denominator

Consider unrestricted withdrawals and full timing. Allow continuous H in the componentwise box [a,b] with sum a>0. Let the matched demand fraction be p in (0,1]. We can maximize unmatched uses to leave demands pH. Increasing stock capacity only helps, so use the maximum stock vector in its independent box. Let A and B denote the minimum hidden counts at a and b, respectively (here B is a scalar, separate from timing limits). Write s for total hires and Y for sum b.

For any H the minimum hidden count is at least A by demand monotonicity, and at least B−p(Y−s) because all extra demand up to b could be treated as hidden. Dividing by s gives a decreasing and a nondecreasing bound, since B≤pY. They cross at s*=Y−(B−A)/p in [sum a,Y]. This gives the lower bound A/s*.

Take a maximum stock-to-month flow with month capacities p a. Increase month capacities to p b and augment to a maximum. Each month-to-sink arc has nondecreasing flow along simple augmenting paths. Let e_t be the original unsent demand and f_t the final flow at each month. A month with e_t>0 cannot gain any flow. Otherwise truncate the final assignment separately at each month to min(f_t,p a_t), dropping excess from incident stocks. This meets all low capacity constraints and strictly improves on the original low maximum, a contradiction.

Choose H_t=(f_t+e_t)/p. By the previous paragraph a≤H≤b. This realizes hidden count sum e=A at total s*, proving sharpness. For rational quantities scaling to integers suffices. For reals use a finite shortest-path augmentation algorithm. This argument works for disjoint blocks too, since each block has its own snapshots. The result concerns a continuous relaxation when the fractional allowances do not generate integral counts. The conservative primary statistic A/Y remains a valid lower bound even when its two endpoints cannot be realized simultaneously.

## Scope of delayed starts

A recorded hire whose episode is present at either adjacent snapshot must consume one such position, even if filling precedes payroll entry. Charge it to the right if present there, otherwise to the left. No snapshot token can be used twice. This proves the unrestricted-withdrawal lower bound without requiring instantaneous starts, provided right-snapshot assignments respect the chosen B. Delays may destroy the lower exit quotas, since a filled position can disappear before its payroll month. The restricted feasibility test is conditional on the stronger timing model. Assigning a late hire to an unobserved episode says nothing about how long ago that episode started. In particular, it need not have opened and closed within the month.
