# Follow-up • Continuous bands

Proposed after seeing the primary reversal and its reversal at .010 cycles. This mathematical extension tests whether infinitely dense wavelength sampling would remove the aliases. No generalization to independent instrument noise. Retain the model and bounds of protocol.md.

For continuum bands [575,605], [450,650] and [405,700] predict exact first nonzero common fringe alias at per-reading error

    ε* = (p(m)−p(L))/(2(p(m)+p(L))),
    p(w) = 1/w − 1/(z w³), z=1/L²+1/(LH)+1/H², m=√(3/z).

Derive via equioscillation. Predict physical model feasibility within the given rectangle at equality even at known a=1 by taking D=u, v determined by p, opposite slopes. Check all three with outward interval arithmetic, including 0<D<S and |v|≤β(2S−D). Predict ε* below .001 in the narrow band, in (.005,.010] in the spread band and above .010 on the full band. A predicted threshold fails if the unconstrained minimizer is infeasible or the numerical bracket is wrong. Retain a lower bound only if physical feasibility fails. A common-order test is sufficient for the continuous-band question since the fringe order cannot change continuously for 2ε<1/2. Finite panels could still admit mixed orders.

At each registered ε and with no reference or each registered reference, predict the zero-order upper bound (2ε·589.3/90+Sr)/(1−ρ+r) is attained even for all wavelengths simultaneously on [405,700]. Use the tangent to (1+x)^(−1/2) at zero, check slope and stress feasibility and compare to all exact computed zero-order values with both coefficient uncertainties. Distinguish these from fixed-coefficient controls. No new sample or search across alternative bands.
