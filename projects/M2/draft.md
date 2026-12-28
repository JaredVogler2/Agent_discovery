# How much reserve energy can local battery dispatch summaries miss?

Methods note for review · 28 December 2026 · Possible venue *Journal of Energy Storage*. Authorship and priority remain open.

## Abstract

A battery must add a power increment R during D scheduled ticks, with H steps allowed to ramp up and H to return to baseline. We ask how much additional initial energy is needed for any one such intervention on a known schedule. If a baseline cumulative withdrawal maximum occurs late enough for a complete plateau, the required energy lies between that maximum plus DR and the same quantity plus 2(H−1)R. Both extremes can hold for schedules that agree on the locations and values of every global power and cumulative withdrawal extremum, and on every contiguous power-window histogram through any prescribed finite length. We give a summary of at most 2H+D−1 affine functions plus a feasibility limit that instead determines the exact requirement. The results concern an idealized single call with a power return and no energy restoration.

## Motivation

Reserve provision involves power, ramping and energy margins [1–3]. A known cumulative withdrawal range is useful for ordinary storage sizing [4]. An additional reserve obligation depends on when the baseline leaves ramp headroom relative to the energy peak. This matters for deciding which statistics to retain from a detailed schedule. We study deterministic information loss rather than reserve procurement or grid control. Reconstruction from local word counts is itself well studied [5]. Here we seek two schedules with identical local counts that exhaust the full ramp-related energy gap while also matching their extrema and timing.

## Model

Time steps have unit duration. Power p₀,…,p_T is positive on discharge, bounded in absolute value by P, and changes by at most C in either direction each step. The initial value p₀ specifies the starting power. Put S₀=0 and S_t=Σ_{j=1}^t p_j. Ignore conversion losses, leakage and degradation.

One call may start at any integer a≥0 such that s=a+H, e=s+D−1 and b=e+H≤T. At least one start is available. The increment u is zero through a and from b onward, exactly R≥0 on s,…,e, and between zero and R during the intervening steps. Actual power p+u has the same caps and ramp constraint. The scheduled baseline is known in full. The responder can adapt to the call time. No rebound charging, second call or recovery of the original energy inventory is required.

E(R) is the smallest initial inventory sufficient to keep energy nonnegative for no call and every possible single call. For a fixed realized response the requirement is its maximum cumulative withdrawal. Sufficient upper capacity is E(R)−min S because u is nonnegative. Thus we isolate an initial energy requirement without assuming a particular nameplate rating.

## Exact response and summary

For a start a the call can be served under power and ramp limits precisely when R does not exceed all three quantities

- P−max_{s≤t≤e} p_t,
- HC+p_a−p_s,
- HC+p_b−p_e.

Necessity follows from plateau power and the two anchored transitions. Before the plateau, on a<t<s, every feasible actual power is at least max(p_t,p_s+R−C(s−t)). After the plateau, on e<t<b, the corresponding bound is max(p_t,p_e+R−C(t−e)). Taking these lower bounds simultaneously works. Each maximum is C-Lipschitz since both terms are, and the anchor conditions ensure agreement at a and b. At s and e the maxima agree with p+R. Baseline feasibility ensures the added amount never exceeds R. The lower power bound follows from raising power and the upper bound from the plateau and baseline caps. This response minimizes every prefix withdrawal, including energy after the call. Integer data yield integer minimizing responses. The minimum of the three limits across starts gives the common feasible maximum R*.

Let M=D+2(H−1), the number of ticks where increments are allowed. Within one such interval, define slack δ_t equal to p_t−p_s+C(s−t) before the plateau, zero on it, and p_t−p_e+C(t−e) after it. Each slack is nonnegative. The minimizing increment is max(0,R−δ_t). At a given prefix, the sum of these terms equals the largest jR minus the sum of the j smallest slacks in that prefix, maximizing over j including zero. This follows by independently selecting the positive terms. Thus over every start and prefix we can keep just the largest intercept A_j for each slope j=0,…,M, adding S_t before comparing candidates. Include no call by setting A₀=max S. For all 0≤R≤R*,

> E(R) = max_{0≤j≤M} (A_j+jR).

For each new slack update the intercept for selecting j terms to the larger of the previous value and the previous j−1 value minus δ_t. At the last responsive tick use the suffix maximum of S from there onward since all subsequent response sums are constant. Earlier unaffected prefixes need only A₀. This direct implementation takes O(TM²) arithmetic operations with O(T+M) working storage and O(M) retained numbers. It makes no minimality claim. For a given initial inventory I≥A₀, the maximum reserve is the smaller of R* and the least (I−A_j)/j over positive j.

## Tight energy gap

The plateau alone requires B(R)=max_t[S_t+R min(D,max(0,t−H+1))], since the earliest call maximizes plateau ticks completed by each time. There are only 2(H−1) nonplateau response ticks, each adding at most R. Consequently

> B(R) ≤ E(R) ≤ B(R)+2(H−1)R.

If S attains its maximum at some t≥H+D−1, B=max S+DR. This timing condition matters when the deepest baseline draw occurs near the initial tick.

### Matched schedules at the two endpoints

Fix H≥2, D≥1 and a local window limit K≥1. Set m=H−1, C=2 and P=4m+2. Separate all nonzero parts below with at least K+2H+D zero ticks and put such guards at both ends.

1. Start both schedules with a positive triangular pulse rising by one per step to 4m+1 and falling symmetrically. Its area is A=(4m+1)².
2. Insert one of two pulses of peak 4m, plateau length D and mirrored descent. The smooth ascent takes 4m steps of one. The rapid ascent takes m steps of two, 2m steps of zero and m steps of two. Both have area L=16m²+4m(D−1). Indeed their ascent increment lists are palindromes with the same length and sum, so ascending powers at reflected times sum to the same peak.
3. Charge at −1 for A+L ticks. Insert the other pulse and finish with L ticks at −1. Compare the two possible orders.

The records end with zero cumulative withdrawal. Power extremes are on the common triangle and charge intervals, with identical values and times. Withdrawal reaches its maximum A+L after the first pulse following the triangle and its minimum zero at the same times in each order. Each local window of length at most K touches at most one nonzero part. All windows touching a part are determined by that part surrounded by zeros. Their multisets and the remaining counts of zero windows are therefore identical. The record length may grow with K.

Every H consecutive transitions include at least one change of magnitude at most one. Thus full-window upward and downward margins are at least one. The common triangle gives R*=1. For every 0≤R≤1 the rapid pulse's plateau can be matched exactly by a call. All m transitions immediately into it and m immediately out of it saturate the ramp, forcing the full increment on each of the neighboring m ticks on either side. This adds MR before the energy peak when the rapid pulse comes first.

When the rapid pulse comes second, any call requiring extra increments outside the plateau must encounter a step of magnitude two on the corresponding ramp. Else one unit of spare ramp suffices at either plateau edge. Such a call cannot add energy before completion of the first recharge, by the guard length. The remaining baseline peak is L, and L+MR ≤ A+L+DR because A≥2mR. All other calls add at most DR. The lower endpoint is attained. This proves that any point predictor using only these identical summaries incurs absolute error at least (H−1)R on one record. The midpoint between the endpoints reaches this worst-case bound on the late-peak class when common feasibility is known.

![Two schedules with matching extrema and different reserve needs](example.svg)

**Figure 1.** For H=2, D=1, K=1 and R=1, both schedules peak at 41 energy units of cumulative withdrawal. The horizontal reference lines show the required initial inventories 44 and 42. Power and energy are in model units.

## Verification

We committed the [protocol](protocol.md) at 63135b6. The integer test exhausts baselines with initial and final powers zero and all feasible intermediate integer powers for T in {5,6,7}, C=P=2. For each admissible combination of H in {1,2,3} and D in {1,2}, we checked R in {0,1,2} by enumerating every integer ramp response at each start. These are deterministic parameter cases with repeated schedules.

|Result|Cases|
|---|---:|
|Power or ramp infeasible|41,919|
|E equals B|55,499|
|E strictly exceeds B|5,779|
|Total|103,197|

Among the strict excesses 89 reached the upper bound. The direct response enumeration and the summary agreed throughout. A [separate state propagation](review.md) reproduced the integer classification totals.

For T=5,H=2,D=2 and T=6,H=2,D=1 the original response constraints leave two free, nonadjacent powers. Intersecting all their box and neighboring ramp constraints gives a rectangle. Its lower corner minimizes every prefix, and we checked all vertices. We tested zero, all pairwise intersections of the retained summary lines in the feasible domain, the feasible limit, intervening midpoints and one-third above the limit. The exact rectangle test agreed at 7,754 feasible and 1,456 infeasible probes. The proof supplies the continuum guarantee. For the construction, all 125 pairs at H=2…6, D=1…5 and K in {1,2,4,8,16} matched every summary and attained both predicted endpoints at R=1 and R=1/2, also verified independently.

## Limits and next test

The upper and lower formulas concern energy conditional on meeting the power and ramp inequalities. The local histograms omit the absolute locations of ramps. A clocked power trace or separate information about those locations can distinguish the examples. Equality of baseline cumulative extrema does not imply equality of cumulative trajectories. Neither occurrence rates nor economic impacts were measured. Real product rules can require specified deployment curves, state restoration or repeated calls. A next test should fix such a rule before comparing this summary with independently logged high-frequency schedules and a full optimization for that rule. The [prior-work screen](sources.md) leaves possible overlaps with reserve deliverability studies.

## References and code

1. [Reserve Deliverability-Constrained Battery Energy Storage Sizing for Renewable Power Plants Considering Cycling Degradation](https://doi.org/10.3390/electronics15153442).
2. [Conditional reserve deliverability from a battery providing photovoltaic ramp firming](https://doi.org/10.1007/s44291-026-00312-w).
3. Xu et al. [Optimization-Based Ramping Reserve Allocation of BESS for AGC Enhancement](https://arxiv.org/abs/2204.11270).
4. Zhang, Kumar and Xie. [The Transmission Value of Energy Storage and Fundamental Limitations](https://arxiv.org/abs/2407.09428).
5. [Unique Reconstruction of Coded Sequences from Multiset Substring Spectra](https://doi.org/10.1109/isit.2018.8437909).

[Reproduction instructions and evidence](README.md). All examples are synthetic.
