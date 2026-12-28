# Q4 • Registration before synthetic orbit tests

Does rounding change a prescribed 433-node / 30-turn repeat classification even after allowing uncertain secular acceleration? A rounding flip at an arbitrarily selected boundary is easy. The substantive question is whether an entire uncertainty interval can stay on opposite sides before and after rounding. Only format documentation and literature inspected. No real elements, observations, launches or satellite-specific propagation.

## Synthetic model

Use revolutions, mean solar days and km. Epoch phase is an ascending node. Let n(t)=n+B t/30, where B is the increase in Keplerian mean motion over 30 days, in rev/day. This transparent sensitivity parameter is not a physical atmosphere. For fixed inclination i, c=cos(i), define a(n)=[398600.4418 (86400/(2πn))²]^(1/3), j(n)=1.5 × 0.00108262668 × n × (6378.137/a(n))². Use circular first-order secular J2 rates:

    u = n + j(n)(4c²−1)          ascending-node phase rate
    w = 1.00273790935 + j(n)c     Earth rotation relative to node

Let T solve ∫₀ᵀ u dt=433. Let L=∫₀ᵀ w dt. A pass means |L−30|≤10⁻⁵ turns. This is a prescribed rotation count, about 400 m tolerance at the equator. Do not wrap other rotation counts into this repeat. Round n to nearest 10⁻⁸ rev/day and i to nearest 10⁻⁴ degree independently. Other inputs are exact by definition. No claim to implement SGP4 or compare actual TLE and OMM data.

## Tests and controls

Primary prediction: over the **continuous** domain n in [13.5,15.5], i in [20°,160°], no paired rounding flip is robust over B in [0,2×10⁻⁶] rev/day. Robust means one encoding passes for every B and the other fails for every B. Seek a proof via derivative bounds including the perturbed event time, monotonicity and interval overlap or produce a counterexample. This definition is deliberately stronger than testing a single drag setting. Do not equate a failed proof with confirmation.

Secondary prediction: at least one flip is robust over [0,10⁻⁷] on a fixed stress lattice. Use n=13.5 + k×10⁻⁷ + 4×10⁻⁹, k=0,…,19,999,999 and i=d±0.000049° for integer d=21,…,159. Include both signs separately. Near-edge decimal phases are chosen to stress rounding, not to estimate natural frequencies. Use monotone searches to count every qualifying k. Report both directions and maximum endpoint separations from the pass boundary for selected witnesses. Run the same lattice for B=0 and the primary band. Also count switches for inclination only, mean motion only, and both with J2 disabled. For a centered decimal control set both residuals to zero, which must never switch. Exact integrals or controlled quadrature, high precision checking of boundary bins, independent implementation and closure residuals required. Any unresolved comparisons remain separate. No significance tests or physical prevalence claims.
