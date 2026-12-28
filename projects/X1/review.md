# Independent repair argument

The lead used the [case table](cases.csv) and registered design before receiving the investigator's outcomes. In radians put F(a,b)=2 atanh(tan(b/2)/tan(a/2)). This is the log magnitude at S. At C the contribution is −F(π−a,b). Differentiation gives F_b=sin a/(cos b−cos a) and F_a=−sin b/(cos b−cos a). Therefore F_b>|F_a| in the regular chamber.

Write the four ray changes at one vertex as x, x+p, x+p+q, x+q. Their range is |p|+|q|, so independent changes with budget t allow exactly the diamond |p|+|q|≤2t. Here p changes a and q changes b. For each mode, strict derivative dominance makes a pure q change of magnitude 2t the unique local maximizer in either score direction. With fixed central rays only |q|≤t remains. Hence the fixed threshold doubles. To attain the independent optimum everyone would have to attain the local maximum simultaneously. A switch of mode requires opposite values for a shared side, impossible at positive t.

For each sharp S,C pair let side changes be x₁,x₂,x₃. The corrected arguments in the positive and negative F terms have first-coordinate difference x₃−x₁. The second-coordinate difference is at most

    −2ε + 2t − max(x₁,x₂) + min(x₂,x₃)
    ≤ −2ε + 2t + min(0,x₃−x₁).

This follows by bounding both exterior shifts at each vertex. For t<ε the second coordinate loses more than any favorable decrease of the first. Integrate the derivative inequality on the straight segment between argument pairs in the convex chamber. The signed pair score is strictly negative. Both pairs remain negative, even allowing free side lengths. Setting the two b values to their common midpoint at fixed central rays attains equality at ε.

The [independent bisection](independent.py) uses the tangent quotient directly. The [output](independent.txt) confirms all 243 sharp independent budgets, 81 compatible controls, 427 regular mixed cases and 59 outside the margin. The final lower-family witness costs 1.005327 times the independent budget. This comparison checks a witness and does not assert optimality of the lower-family construction.

## Checking the continuous bound

For adjacent side changes x,y, the extreme exterior correction q is t−max(x,y) or −t−min(x,y). Round each side with one common random threshold in the fractional cell coordinate. This mapping is monotone, so it preserves the ordering used in the max or min, even when two rounded values coincide. Hence the correction and each half-angle remain unbiased.

Compare any two threshold outcomes. The two side changes move in the same direction, by zero or one step h. The change of y−x therefore has magnitude at most h, and the change of the selected q has magnitude at most h. Each half-angle (y−x±q)/2 thus ranges over an interval of width at most h, with variance at most h²/4. A positive log-sine or log-cosine term loses at most half that variance times its curvature bound by Taylor expansion about the mean. A negative log term is convex and cannot lose in expectation. Some joint threshold therefore achieves the claimed grid error, even when the maximizing directions include ties.

The [endpoint audit](verify.txt) bounded 424 of 427 mixed budgets to within 1% of the independent cost. One interval straddled the factor 1.5 decision. These are chosen angles, with no sampling interpretation.

## Targeted decision and prior work

The original [32-interval calculation](certificates.csv) left only case 780 undecided at factor 1.5. After [registering a narrower test](threshold-plan.md), the [integer check](threshold.py) evaluated a feasible grid at 1.4999999 times a lower bound for the independent cost, rounding down. Its [score after deducting the error allowance](threshold.txt) is strictly positive. Along the segment from the original to a maximizing configuration the score must cross zero. Thus this case falls below 1.5. Keep 375 above, 51 below and one undecided as the primary result. With this targeted follow-up the split is 375 above and 52 below.

Repeat Crossref search, 2026-12-28 UTC. Six titles per query for “rigid flat foldable origami quadrilateral angle adjustment optimization compatibility fold multiplier mesh”, “rigid origami loop constraints tolerance manufacturing sector angle errors crease pattern inverse design”, and “flat foldable quadrilateral mesh origami compatibility repair error propagation”. Relevant prior topics include [exact quadrilateral tilings](https://doi.org/10.1103/PhysRevE.98.032112), [mesh design and deformation](https://doi.org/10.1016/j.jmps.2020.104018), and [square-twist crease assignments](https://doi.org/10.1016/j.mechmachtheory.2020.103947). A claim of originality would have to concern the sharp correction ratio or its certification, beyond compatibility of a given pattern. This title screen cannot establish such priority.
