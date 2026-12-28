# How many reversals survive a hold error?

The [registered follow-up](repeated-plan.md) asks what happens when the diminishing amplitudes of the smooth example in the [original note](draft.md) are disallowed.

Take H(D)=5/2−√D for 1≤D≤4. Let h be nonnegative, nonincreasing, 1/2-Lipschitz and of total variation at most one. Require h−H≤−r at both endpoints and alternate between values ≥r and ≤−r for k complete excursions. The margin protects signs against errors strictly smaller than r. Equality may give a tie.

## Exact recurrence

Set x=√D−1, so H=3/2−x. On any interval [u,v] in x, monotonicity and the slope bound imply

    −(v²−u²)/2 ≤ (h−H)(v)−(h−H)(u) ≤ v−u.

A rise needs at least 2r of x. A fall needs an increase in x² of at least 4r. Both bounds are attained, the first at constant h and the second at slope −1/2 in D. Start x₀=0 and put

    yᵢ=xᵢ₋₁+2r,    xᵢ=√(yᵢ²+4r),    i=1,…,k.

Both operations increase with their input, so no schedule can make its i-th return sooner. The final xₖ increases continuously and strictly with r from zero to above one at r=1/2. Hence the unique rₖ giving xₖ=1 is the sharp margin. Start at h=3/2−rₖ and concatenate the attaining segments. The final value 1/2−rₖ is positive, giving total variation exactly one. This schedule works for every smaller margin. It has corners and belongs to the registered Lipschitz class.

## Limit and finite bounds

Put p(x)=x/(1+x). Integrate p over each excursion [u,y] followed by [y,v] at the sharp margin. On the rise integrate p against dx over length 2r. On the fall integrate 1−p against x dx, also of mass 2r. Monotonicity sandwiches the combined integral between 2r[1+p(u)−p(v)] and 2r[p(y)+1−p(y)]. The correction telescopes because adjacent excursions share an endpoint. The total integral is 1−log 2, giving

    (1−log 2)/(2k) ≤ rₖ ≤ (1−log 2)/(2k−1).

Thus k rₖ tends to (1−log 2)/2, about 0.153426. The upper bound limits k at every positive tolerance.

## Checks

[Integer bisection](repeated.py) encloses iterated square roots with directed rounding at 36 decimal places and rechecks the widened brackets at 20 places. The [output](repeated.txt) lists k, lower and upper rₖ, then lower and upper k rₖ. For k=1 it recovers (√2−1)/2. For ten excursions the sharp margin is about .015786. An [independent optimization](repeated_check.py) over durations and holds [agreed numerically](repeated_check.txt) for k=1,2,3,5. These bounds refer to hold errors. They do not give a lower bound on event-time differences.
