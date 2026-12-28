# Geometry and inverse result

## Exact projected feasibility in the stated ribbon class

Centerlines in the projected plane form a trellis of unit pitch along each family. Let γ be the departure from orthogonality, c=cos γ and s=sin γ. An ideal ribbon has constant width perpendicular to its projected axis. Above every point of its strip it occupies a vertical segment of length t centered at height z(u), where u is distance along the projected axis. Assume |z|≤t/2 and |z(u)−z(v)|≤S|u−v|. The rectangular vertical sections remain level across width. Heights are periodic. All ribbons pass both above and below others. Contact is allowed. At a projected crossing, nonpenetration and the vertical bound force the upper center to +t/2 and the lower to −t/2 **throughout the overlap**. A switch is a change in over/under state between consecutive crossings including wraparound.

**Parallel neighbors.** Projected perpendicular spacing is c. If c is less than the neighbor mean width q, the strips overlap on a positive-width band. Take a line in that band parallel to the ribbons. The difference of the center heights on the line is a continuous function. When the first reaches +t/2 the difference is nonnegative and when it reaches −t/2 it is nonpositive. Thus the centers coincide somewhere on the line and penetration follows. Conversely c≥q for all adjacent pairs precludes parallel interior overlap, including nonadjacent pairs by summing spacings.

**Crossing projection.** In coordinates along and across the traveling ribbon, write local coordinates u,v from a crossing center. For its width w and the crossed width b, the rectangle constraints on the overlap are |v|≤w/2 and |−cu+sv|≤b/2. Hence the entire interval |u|≤(b+sw)/(2c) is a plateau. Between crossing centers one unit apart with mean crossed width q, the available distance is 1−(q+sw)/c. A switch requires enough distance to travel vertically by t. Consequently

$$
 (1-t/S)c \ge q+w s.
$$

These inequalities suffice as well. Under parallel packing, |b₁−b₂|/(2c)<1 for adjacent crossed widths because their sum is ≤2c and both are positive. The left and right interval ends thus both increase along the ribbon. Keep the full run at the assigned height when neighboring signs agree. At a switch interpolate linearly between the last plateau end and the next start. The inequality gives slope at most S. Monotone interval ends prevent other plateaus from intruding into these ramps. The construction repeats on each ribbon and satisfies every crossing simultaneously. The test allows arbitrarily varying axial forces within the kinematic definition and has no tension limit.

Write β=1−t/S. All tested configurations are feasible at γ=0. Each switch has limiting angle

$$
 \arccos(q/\sqrt{β^2+w^2})-\arctan(w/β).
$$

Take the minimum of these and the packing angles arccos q. With uniform widths every switch has the same threshold and every allowed pattern has switches. In the [height check](validate.py) the four corners of each projected overlap fix its interval. A linear feasibility problem imposes periodic height bounds, contact and slopes at sorted endpoints. It was run 0.0001° below and above each proposed limit. The construction proves why endpoint feasibility extends between nodes.

## Which axial laws can distinguish the cells?

At zero shear suppose prescribed axial strain e moves adjacent crossing centers apart to 1+e. Transverse pitch stays fixed. For each family c and gap class q let N and B count switches by narrow and broad traveling ribbons. With widths a and ra, let T=N+rB. At each fixed layout all links in a class have the same total weight, regardless of switching. If energy is a sum of own width times a function of family, q, switch and strain, the only layout-dependent choice left to the pattern is the multiplier aT on the switched-minus-flat energy. Thus equality of the T values in each family and class suffices for equality of the complete curves. This is a constrained affine displacement model with prescribed plateaus, without separate minimization over redistributed yarn slip.

For the registered law let g=1−q, L=√((g+e)²+δ²) and L₀=L at e=0, with δ=t on a switch and 0 otherwise. Energy per unit width (L−L₀)²/(2L₀) gives force

$$
 F_δ(g,e)=(g+e)/L_0-(g+e)/L.
$$

When r>1 the distinct gaps give distinct g. Equality of curves means a linear combination of D_g=F_t−F₀ vanishes on an open interval. Its second derivative is the same combination of

$$
 3t^2(g+e) ((g+e)^2+t^2)^{-5/2}.
$$

These functions are linearly independent. Continue analytically from the strain interval in the open complex strip |Im e|<t, choosing the positive real branch there on the real axis via an analytic logarithm of the nonvanishing quadratic. The identity theorem gives zero throughout the strip. Approach −g+it vertically from inside. Only the term for this g diverges, since the numerator tends to a nonzero value and all other denominators stay nonzero. Its coefficient therefore vanishes. Repeating recovers all T values. This proves necessity for the specified law and ideal full curves. Generic matching under unknown laws is not claimed.

For irrational r, integer N,B are individually determined. They specify the presence of each switch class, hence the limit. Even at rational r the only potential exceptions require ΔN=−rΔB with both differences nonzero in some class. Two broad and four narrow traveling ribbons give |ΔN|≤24 and |ΔB|≤12. The [finite test](rational.py) groups every attainable count vector for each layout at every such reduced ratio. Base-32 coding of twelve counts is injective and fits 60 bits. The denominator-scaled signatures have entries ≤576 and fit six base-577 digits in signed 64 bits. Only r=3/2 and r=2 yield different limits over [1,5/2] at a=.25, t=.04, S=.5. At r=1 all physical width classes merge. [Rational checks](certify.py) enclose each candidate minimum using x=sin γ and 1−x²≥(q/β+wx/β)², also taking β=1,w=0 for packing. Each isolated threshold has a unique normalized constraint in its bracket. Equal normalized constraints give identical roots, while disjoint brackets establish strict order. This verifies the angular distinctions apart from any floating tie threshold.

## Detuning the selected pair

The [counts](validation.txt) show identical warp histograms. In the weft, cell A minus B has (+4,−2) in the mixed class and (−4,+2) in the broad pair class. Their exact force difference is

$$
 a(4-2r)(D_{1-a(1+r)/2}-D_{1-ar}).
$$

For e≥0, g²/(g²+t²)^(3/2)≤∂F_t/∂e≤1/g by direct differentiation. Since F₀=e/g, it follows that −1.5t²e/g³≤D_g≤0. Thus the absolute discrepancy is at most 1.5a|4−2r|t²e/(1−ar)³. Small changes near r=2 can hide the discrete difference in finite-precision tension data even when ideal exact equality is lost.
