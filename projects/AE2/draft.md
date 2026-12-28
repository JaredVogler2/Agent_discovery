# Matched axial curves and distinct geometric shear limits in periodically coupled ribbon weaves

*Theory and computational methods draft for possible consideration at Mechanics of Materials. AI-assisted work, pending external review. No submission or authorship decision.*

## Abstract

Can a mixed-width weave's two axial response functions determine its geometric shear range when neighboring bends interact? In a tight-height ribbon model, every admissible rational broad-to-narrow width ratio p/q>1 permits a balanced pair of 2(p+q) by four repeats with identical weighted distributions of entire signed ribbon histories and different shear limits. This matches all independent-ribbon responses linear in traveling width. For a specific periodically relaxed director model, complete axial forces at even one fixed coupling identify weighted gap-switch counts and a quadratic angular form. At irrational ratios the counts determine the geometric limit. In an exhaustive six-by-four population at ratio two, the force-equivalence partition is identical for every strictly positive coupling, with 18,852 classes across 64 fixed row layouts. The six-by-four constructed pair gives limits of 32.954° and 40.491°. Results are theoretical, conditional on the strip constraints and restricted mechanics.

## Background

Analytical studies connect extension, bending and shear in plain weaves [1]. Unit-cell geometry under shear [2], supported yarn models [3] and discrete cloth simulations including yarn interactions [4,5] show why a geometry-only threshold cannot stand in for a measured failure load. The earlier [AA4 study](../AA4/draft.md) developed a projected-contact model where independent free spans could match axial response despite different shear ranges. A bending penalty depending on successive angles could distinguish cells sharing those single-link counts. Here we match whole ribbons, then identify exactly which statistics one coupled energy can reveal.

## Construction

Rows and columns are periodic ribbons on a unit-pitch grid, with widths a and ra, vertical thickness t, level cross sections, center height in [−t/2,t/2] and slope magnitude at most S. Each changes over/under state. Projected crossings stay pinned while the grid shears from orthogonality by γ. No interpenetration is allowed. For adjacent ribbons of mean width u the parallel packing requirement is cos γ≥u. A traveling ribbon of width w changing sides between them also requires

    β cos γ ≥ u + w sin γ,        β=1−t/S.

The full contact plateaus consume projected space, leaving a distance of at least t/S for each switch. A ramp construction gives sufficiency [6]. We use ra<β. Shear range refers to existence of a compatible height field.

For reduced r=p/q>1, choose two identical row-width blocks each containing q separated broad and p narrow rows with broad indices 0,2,…,2(q−1). Choose two broad then two narrow columns. Let y consist of p+q pluses followed by p+q minuses, and flip y on broad rows only to get x. A plus denotes row over column. Construct cells A and B with respective columns

    [x, y, −x, −y]         [x, −y, −x, y].

Each family is balanced. Record each ribbon's directed cyclic word of traveling signs with a mark for the width crossed at every position. Accumulate the traveling width under each word, distinguishing the families. For columns, the changed words are cyclic translations preserving all width marks. For rows, the signed types exchange between p narrow and q broad copies, with equal total widths pa=qra. Every additive family law weighting a common full-cycle functional by traveling width therefore agrees, including periodic interactions within a ribbon. This statement permits direction and sign sensitivity. A broad traveler switches between broad neighbors only in A. Its limit is strictly smaller [6].

![Six rows by four columns, teal rows and orange columns, with the critical broad intersections boxed](pair.png)

**Figure 1.** The ratio-two repeat units at a=0.25, t=0.04 and S=0.5. Dashed boxes show the broad rows at the adjacent broad columns. The graphics encode over/under order in the undeformed state.

The row count is sharp when the column-width cycle contains a unique adjacent broad pair and one design removes all broad-row switches there. Each directed switch lost from broad rows requires p/q times as many replacement narrow rows. Balanced columns force equal changes in each direction, so there must be at least 2q broad and 2p narrow rows. The [proof](proof.md) states the exact conditions. In particular, the bound is for matching signed histories.

## A periodic director model

At zero shear and family strain e, projected free spans are g_i+e with g_i=1−u_i. Crossed widths and transverse pitch remain fixed. Signed height differences d_i belong to {−t,0,t}. Define ℓ_i(e)=hypot(g_i+e,d_i) and α_i=atan(d_i/(g_i+e)). For each ribbon take dimensionless energy per unit width

    Σ (ℓ_i(e)−ℓ_i(0))²/(2ℓ_i(0))
      + min_θ ½ Σ [(θ_i−α_i)²+(θ_{i+1}−α_i)²+κ(θ_{i+1}−θ_i)²].

The periodic θ are internal rotations, independent of plateau tangent. At κ=0 elimination gives a penalty of one quarter the sum of squared successive angle differences. Positive κ requires a periodic solve. The Hessian is twice the identity plus κ times the cycle Laplacian, hence positive definite. Negative strain derivatives at zero can reflect relaxation of the initial angular energy. The force proxy is the derivative of total weighted energy with respect to imposed strain. We make no stress-free reference claim.

**Inverse result.** Observe this force on an open strain interval separately per family at a single known finite κ≥0, keeping layout and physical parameters fixed. Write T_g for total traveling width switching at gap g, counting repeated links. Express α as a signed incidence matrix times A_g=atan(t/(g+e)), combining identical gaps. The minimized angular energy summed with width weights is a quadratic form AᵀCA. Two forces agree exactly if and only if both T and C agree.

To see necessity, the energy difference is constant on the strain interval. Non-switch stretch terms are polynomial. At −g+it, a double continuation loop restores every square root but translates only the corresponding arctangent by a full turn. Repeated loops force the quadratic difference to be constant on a translated integer lattice. Hence its matrix vanishes. A single loop then isolates each switch weight by flipping one root. [Full derivation](proof.md) includes sufficiency and the fixed total weights for non-switch links. With irrational r each count T_g/a uniquely separates the narrow and broad integers. Thus both family curves together identify all switch types and the geometric limit. This is a uniqueness statement with ideal functions, without a stability claim.

## Computational tests

We [registered](protocol.md) the family before computing it. For all 33 reduced ratios in (1,2.5] with q≤8 the signed distributions agreed exactly and A had smaller range. At r=2 the two limits were 32.9537628° and 40.4911779°. Direct height feasibility, determined from projected corner coordinates by linear programming, passed 0.0001° below each angle and failed the same distance above. Equalizing widths to 0.25 gave 59.5951826° for both. Across r, both families, e=0,0.01,0.05,0.1 and κ=0,0.1,1,10, the largest discrepancy across matched energy and derivative components was below 2.5×10⁻¹⁴. Independent least squares at ratio two reproduced all 64 energy, derivative and rotation triplets within 5.1×10⁻¹³ [7]. Coupling mattered. For A at ratio two and e=0.05 the row rotation energy increased by 0.006599 between κ=0 and 10.

![Contact limits at 33 ratios and row force discrepancy under a one percent change of broad-row energy weighting](limits.png)

**Figure 2.** Each width ratio in the left panel has its own repeat construction. The right panel keeps r=2 and varies only the broad row material weight. A 1% increase gives a maximum absolute derivative gap of 5.493×10⁻⁵. Squaring traveling widths in place of linear weights gives a maximum absolute gap of 0.00137321 on this ratio-two grid. Neither control represents a measured material law.

### Exhaustive reduced comparison

A [follow-up](inverse-plan.md) reused the 1,860 labelled balanced six-by-four arrays at each of 64 row-width assignments, always with column flags 1100 and r=2. Counts sum classes within layouts. A mixed class contains one pattern switching on a broad row across the broad pair and another without any such switch. A refinement can split a mixed class into multiple mixed classes.

| Criterion, tested on both families | Classes | Mixed |
|---|---:|---:|
| T alone | 15,056 | 72 |
| T and C at κ=0 | 18,828 | 78 |
| T and C at κ=1 | 18,852 | 78 |
| T and C simultaneously for all κ≥0 | 18,852 | 78 |
| Histories allowing complement and reversal per ribbon | 18,852 | 78 |
| Signed cyclic histories | 85,277 | 12 |

The original signed census gave no mixed groups at two or four rows at ratio two and none through six rows at ratio 3/2. At ratio two, [the first T-only miss](reduced.txt) has column derivatives −0.040050 and −0.041561 at zero strain and κ=1. We found no all-coupling equivalence between distinct history distributions once per-ribbon sign and reversal symmetries were removed.

A [final registered check](positive-plan.md) ruled out accidental positive-coupling collisions. Clearing the periodic inverse denominators produces scalar polynomials of degree at most two in κ. Among 5,044 pairs of distinct all-coupling classes sharing T within layouts, 24 pairs agree at zero and none has a common positive root across every component. The proof uses rational elimination including checks for repeated and irrational roots [6]. This gives the same partition at **each** strictly positive κ in this finite population. The inferred equivalence to symmetry-reduced histories follows by refinement and equal class counts. Other repeats and width assignments remain open.

## Limitations and next test

The mathematical control is a common per-unit-width constitutive law. Friction, slipping crossings, compressible sections, changing projected widths or shared degrees of freedom can break it. Real shear tests can be dominated by buckling or boundaries. Inferences require known widths and exact functions. Finite precision may mask detuning even if formal inversion is unique. Physical evaluation should measure geometry and axial stiffness of each ribbon type before comparing the proposed [coupon designs](disclosure.md) under biaxial imaging and independent axial loading. No physical advantage has been demonstrated.

## References and materials

1. [Analytical woven fabric mechanics](https://doi.org/10.1108/09556220210437185).
2. [Unit-cell geometry in plain-weave fabrics during shear deformations](https://doi.org/10.1016/S0266-3538%2896%2900136-4).
3. [A small deflection model for yarn bending in a plain weave fabric](https://doi.org/10.1108/09556221111166248).
4. [Discrete woven structure model, yarn-on-yarn friction](https://doi.org/10.1016/j.crme.2007.02.006).
5. [Yarn-level simulation of woven cloth](https://doi.org/10.1145/2661229.2661279).
6. [Derivations](proof.md), [contact antecedent](../AA4/proof.md) and [prior-art search](sources.md).
7. [Independent computational assessment](review.md) and [reproduction instructions](README.md).
