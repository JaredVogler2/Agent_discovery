# Independent interpolation estimate

The lead derived a second bound on the displacement, then used it to bound derivatives. Here is the argument behind [the calculation](independent.py).

Take any listed Pell pair p,q with q≥5. For every integer j there is a unique n in 0,…,q−1 satisfying np≡j modulo q. Set m=(np−j)/q. Then tⱼ=n√2−m differs from j/q by less than .42/q, since q|q√2−p|<.42. Consecutive nodes are ordered with gaps below 1.84/q. Every target in [−1.25,1.25] lies between nodes within that gap. Both nodes lie in [−2,2], and |m|≤p+2. Reach a node from zero in at most p+q+2 translation steps. While both signs are available step toward zero, starting positive at zero. This stays between −1 and √2 until one sign runs out, then moves monotonically to the node. If all steps are positive the path is monotone from the start. Reverse unit steps are licensed by the same discrepancy bound.

At zero the rotation inequality gives ‖f(0)‖≤ε/√2. Move along the first coordinate, rotate once, then move horizontally from each rotated node. This reaches every pair of bracketing nodes with total error at most (2(p+q+2)+1)ε, staying inside the field. Linear interpolation with unit Lipschitz derivative costs at most gap²/8 in Euclidean norm by Taylor expansion about the query point and cancellation of the linear terms. Interpolate in each axis, giving error at most (1.84/q)²/4 in addition to the node bound.

This displacement bound M holds on the **enlarged square** [−1.25,1.25]². Central differences of half-width h≤.25 on the original core therefore bound each diagonal derivative by M/h+h/2. Set h=min(.25,√(2M)). Bounded successive denominator ratios and q of order ε^(−1/3) give the two claimed upper rates. For ε=0 take q arbitrarily large.

The [numerical comparison](independent.txt) gives j, quantity, illustrative lower and upper estimates. For the two-coordinate sine example the exact translation amplitude factor is 2|sin(π(q√2−p))|. This explains slight differences from the investigator's conservative amplitude using a linear bound on sine. The independent values use high precision without directed rounding.
