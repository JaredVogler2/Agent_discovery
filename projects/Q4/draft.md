# When decimal rounding changes a synthetic 433-node repeat classification

## Abstract

Rounding changes a threshold label easily when a model sits near the boundary. Can that change survive a continuous range of uncertainty in the model itself? In a circular secular J₂ model we compare two encodings of the same initial state under a linear increase in mean motion. We require opposite repeat labels for the entire uncertainty range. On a prescribed decimal stress lattice, joint rounding of inclination and mean motion changes 993 labels at zero drift. Of these, 719 survive a range of increases up to 10⁻⁷ revolutions per day over 30 days. At twenty times that width, a derivative bound proves that none can survive anywhere in the continuous study domain. The result depends on how repeat status is defined and uses no observed or operational orbits.

## Motivation and scope

Repeat-orbit design and injection errors have long been studied ([closed-form design](https://doi.org/10.1016/j.actaastro.2020.12.021), [injection-error optimization](https://doi.org/10.5028/jatm.v10.913)). We ask a narrower question about storing two numbers. Decimal places follow [CelesTrak's format table](https://celestrak.org/NORAD/documentation/tle-fmt.php). Rounding to nearest and the dynamics are experimental choices. These rates do not implement the conversion or propagation of real two-line elements. The [search record](sources.md) describes limited novelty coverage.

We [registered](protocol.md) a wide-band exclusion prediction and a narrow-band existence prediction. In either direction a *robust change* requires one encoding to pass at every allowed drift and the other to fail at every allowed drift. This makes a switch interpretable without knowing the drift. A single crossing at a chosen drift value does not suffice.

## Event and uncertainty model

Set the initial phase to an ascending node. For time t in mean solar days write m(t)=n+Bt/30 in revolutions per day. Take n in [13.5,15.5], inclination i in [20°,160°] and B in [0,b]. Set c=cos i. With distances in km define

    a(m) = [398600.4418 (86400/(2πm))²]^(1/3)
    j(m) = 1.5 × 0.00108262668 × m × (6378.137/a(m))²
    u = m + (4c²−1)j(m)       nodal phase rate
    w = 1.00273790935 + c j(m)    rotation relative to node.

Here u combines the first-order circular mean anomaly and apsidal rates. The sign in w accounts for nodal regression at positive c. Define T by ∫₀ᵀ u dt=433 and L by ∫₀ᵀ w dt. A pass requires |L−30|≤10⁻⁵ turns, about 401 m of equatorial arc. Other integer rotation counts are excluded. Compare the initial encoding to one rounded to 10⁻⁸ rev/day and 10⁻⁴ degree. Either choice at ties is allowed. Domain endpoints are exactly representable.

## Continuous exclusion proof

For b≤2×10⁻⁶ and t≤33 we have 13.5≤m≤15.50001. Substitution gives a>6378.137 and j<0.0253. Since j is proportional to m^(7/3), 0<j′=(7/3)j/m<(7/3)×1.5×0.00108262668<0.0039. Hence 13.474<u<15.577 and 0.977<w<1.029. The node equation has a unique solution with 27.7<T<32.2. Let R=w(T)/u(T), so 0.062<R<0.077.

The event time moves under perturbation. Differentiating both integrals and eliminating the derivative of T gives

    ∂L/∂p = ∫₀ᵀ (∂w/∂p − R ∂u/∂p) dt.

For p=n the integrand D=c j′−R[1+(4c²−1)j′] lies strictly between −0.082 and −0.057. For p=B it is (t/30)D. For inclination in radians the absolute integrand is at most j(1+4R)<0.0331 because |8c sin i|≤4. The same bounds on D and the absolute inclination integrand hold with J₂ disabled.

Consequently at B=0 the absolute shift in L after rounding is less than

    32.2 (0.082 × 5×10⁻⁹ + 0.0331 × 5×10⁻⁵ × π/180) < 0.95×10⁻⁶ turns.

For either encoding, L decreases continuously with B and sweeps a width exceeding 0.057 × 27.7² b / 60 for b>0. At the registered wide limit b=2×10⁻⁶ this exceeds 1.45×10⁻⁶ turns. Both intervals therefore contain the smaller starting value. Even a single common value of L prevents any rule based on L alone from assigning opposite constant labels. The common value may occur at different B in the two encodings. The argument excludes robust changes for any scalar closure tolerance at this event count. It does not exclude pointwise disagreement or locate the exact transition in b.

## Exhaustive lattice check

For integers d from 21 through 159 use both signs of i=d±0.000049° and n=13.5+10⁻⁷ k+4×10⁻⁹ with k=0,…,19,999,999. There are 5,560,000,000 cases per scenario including repeated coordinates in some controls. These near-edge phases intentionally stress decimal rounding.

At fixed B, L decreases with k. Let [l(B),h(B)) be the integer interval passing the test. Across [0,b], the guaranteed passes form [l(0),h(b)). The possible passes form [l(b),h(0)) by continuity in B. Subtracting possible passes of one encoding from guaranteed passes of the other counts robust changes. Swapping their roles counts the opposite direction.

The [implementation](orbit.py) uses the exact integral of j, namely T j(n) times ((1+x)^(10/3)−1)/((10/3)x) with x=BT/(30n), interpreted by continuity at zero. Binary searches use floating-point estimates. Neighboring integer candidates at both edges and every robust witness are rechecked at 55 decimal digits. Interval evaluations at 45 digits bracket each event by changing the estimated time by ±10⁻²⁴ day, checking opposite signs around phase 433 and enclosing L within ±2×10⁻²⁴ turn. Since w>0 the endpoint bounds suffice. Every checked distance from either decision boundary exceeded 10⁻²² turn and each central phase residual was below 10⁻³⁸ turn. All bins resolved. These are numerical checks subject to the arithmetic library. The continuous exclusion uses only the analytic bounds above.

An [independent reviewer](review.md) solved for n at fixed L using four-point quadrature and a fixed-point iteration before reading the main counts. All nine pairs of counts for joint and single-field rounding agreed.

## Results

Entries are losses / gains in repeat status after rounding, by maximum increase B over 30 days.

| Rounding | Zero | 10⁻⁷ | 2×10⁻⁶ |
|---|---:|---:|---:|
| Both fields | 499 / 494 | 355 / 364 | 0 / 0 |
| Inclination alone | 502 / 491 | 355 / 359 | 0 / 0 |
| Mean motion alone | 14 / 11 | 0 / 0 | 0 / 0 |
| Both, J₂ disabled | 0 / 0 | 0 / 0 | 0 / 0 |
| Centered decimals | 0 / 0 | 0 / 0 | 0 / 0 |

![Robust switches by rounded inclination and closure ranges of one witness](closure.png)

*Figure 1.* Left, counts by inclination combining both directions and residual signs. Right, one narrow-band loss. Both wider ranges include passing values. The shaded part shows the portion of the pass region in view.

For each direction we selected the narrow-band joint witness maximizing the minimum distance to a decision boundary over both encodings and all allowed B. Entries below give 10⁶(L−30) at B=0 and B=10⁻⁷, in that order. The thresholds are ±10.

| Switch | Initial i (°) | Initial n (rev/day) | Initial errors | Rounded errors | Minimum margin |
|---|---:|---:|---:|---:|---:|
| Loss | 99.000049 | 14.447327904 | 9.79022, 9.68582 | 10.31698, 10.21258 | 0.20978 |
| Gain | 112.000049 | 14.380354704 | −10.22196, −10.32835 | −9.67635, −9.78273 | 0.21727 |

## Interpretation and limits

The inclination-only results nearly reproduce joint counts. In this model the J₂ term carries all inclination dependence. Removing it removes all switches on this lattice. The motion-only zero-drift switches demonstrate that a small phase shift in the rounding grid can also matter. Counts from the controls need not add because both coordinates affect the same threshold.

Even the strongest narrow-band margins are about nine metres or less in equatorial arc. Those margins describe simulated classification sensitivity. Atmospheric fluctuations, noncircular motion, higher gravity terms ([related design study](https://doi.org/10.2514/6.1990-2899)), phase uncertainty and propagation model errors are absent. No measured drift distribution justifies either chosen band. The deterministic enumeration supports no prevalence estimate or statistical significance test. The useful diagnostic is to compare displacement due to encoding with the full reachable closure interval before attributing a classification change to precision.

This is a benchmark note. A broader submission to *Acta Astronautica* would need more realistic dynamical validation and a deeper literature review.
