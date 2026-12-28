# H2 • Cyclic battery sizing from aggregate energy readings

2026-12-28 UTC. Prospective finite test, algebraic exploration only. No traces examined.

## Question and model

A buffer must absorb prescribed signed power, positive into the store. Only bin integrals, fixed rate caps and zero final drift in stored energy are known. How large can the required usable capacity become if its initial state may be selected for each realized trace? This differs from sizing with an initial state fixed before uncertainty is resolved. No standby losses, spill, simultaneous charge and discharge, forecasts or ramp constraints. This is an audit of cyclic dispatch telemetry, not a recommendation to build a battery from average net load alone.

For unit ticks at signed powers −1, 0, 1 define A_i as bin sum, n_i as length, U_i as number of charging ticks and V_i=U_i−A_i. Internal energy changes by a per charging tick and −b per discharging tick, where a≤b are scaled conversion coefficients. Test (a,b) in {(1,1),(2,3),(4,5)}. The latter two represent round-trip efficiencies 2/3 and 4/5, respectively. Capacity is the range of cumulative internal energy including time zero.

## Predicted algorithm

U_i lies in [L_i,H_i]=[max(A_i,0),floor((n_i+A_i)/2)]. Write λ=b−a. For λ>0 require K=b sum(A_i)/λ to be an integer in [sum L_i,sum H_i], then sum U_i=K. For λ=0 require sum A_i=0. For every feasible profile maximize rise on a circular interval. If the rise starts and ends in different bins, take all positive ticks of those two boundary bins and every tick in the strict intervening bins. Exclude all other ticks. If the endpoints fall in one bin, evaluate both its charge alone and its charge plus all other complete bins. Thus every candidate has boundary set B and interior I. Score

    a sum_B U_i + sum_I (b A_i − λ U_i).

At fixed profile start with U=L, then allocate K−sum L to boundary room, then to outside room, then to interior room. In the ideal case simply maximize boundary charge. Take the largest candidate. This is a joint constraint across bins, unlike choosing local extremes independently. A continuous extension with unequal power caps will be considered by proof separately.

## Confirmation and failure criteria

Enumerate all signed unit traces for bin lengths (3,) repeated 1 through 4 times, (4,) repeated 1 through 3 times, and (2,3,4,3). Group by lengths, efficiencies and A. Independently check all aggregate profiles with −n_i≤A_i≤n_i including infeasible ones. Direct evidence per feasible group will include cyclic trace count, maximum capacity, maximum range of the same cumulative path at bin endpoints only, largest peak and smallest trough over all traces relative to zero, and witness traces. Use integer arithmetic throughout.

- A single error in feasibility or maximum capacity fails the corresponding prediction. Include single-bin, all-idle, all-saturated where feasible, ideal, lossy and unequal-length controls. Report denominators and largest absolute errors by conversion pair.
- For each conversion pair require an example with positive excess over the bin-endpoint maximum. Compare to independent prefix envelopes (largest peak minus smallest trough across all feasible traces). Require at least one strict overestimate at each efficiency. Report maxima of both gaps with concrete profiles. Check whether a strict independent overestimate also occurs when the peak and trough maximizing locations are forced into disjoint bins for at least one lossy profile. Treat absence of this stronger example as an unsuccessful secondary prediction. For this check include both adjacent bins at boundaries and circularly identify the initial/final boundary.
- The additional gross-charge integrality condition should matter for at least one lossy aggregate profile passing continuous interval bounds. Record an example or mark this secondary prediction failed.
- Archive evidence and a separate proof. Verify inverse checks on stored witnesses. No real load traces, fitted parameters, leakage-prone train/test splits, random seeds, sampling uncertainty or hypothesis tests. Counts refer to this design only. Conditions such as noncyclic operation or fixed initial state change the objective. Label any extensions after this plan as exploratory.

## Pre-computation correction

Both listed lossy pairs have λ=1, so fractional K is impossible for the proposed grid. Add (a,b)=(3,5) throughout as a fourth pair with λ=2. Keep the original three controls and test the integrality prediction across all four pairs. No trace evidence inspected.
