# A full-support contrast and its largest possible loss

Use the [registered model](protocol.md) and the [extension](extension.md). Let p,q be the first and second left days, r_i the path days, s_i the interior spoke days, u,v the right days. Write d for the vector with a one in the probe row and zeros elsewhere. Orient edges as registered. H is the incidence matrix with events as rows and column 0 deleted. M has column blocks H and J=diag(t)H.

## Separation

Subtract the two predictions and take within-event pick differences. At the common source A, changes in travel times can be absorbed exactly by the station offsets since the changes are constant at each station. This leaves one probe Pd, up to a choice of overall sign. Here P is the absolute change of

    [T₁(B)−T₀(B)] − [T₁(A)−T₀(A)].

The nuisance differences form the range of M. Independent intercepts place each pair's two raw residuals symmetrically about zero. This attains the lower bound half the within-event difference. Hence for δ=minₓ ‖Pd−Mx‖∞ the two sets of raw predictions lie δ/2 apart in maximum norm. The minima are attained by closed finite-dimensional linear images (also polyhedra with the caps below). Two closed per-pick balls of radius ε touch or overlap iff δ≤4ε, by taking midpoints. With only origins δ=P. With static offsets the two left readings give δ≥P/2. A station 1 correction P/2 and all others zero attain equality. Source B=A gives P=0.

## Exact solution under free affine biases

A contrast w obeys Mᵀw=0 iff signed weights and their time moments sum to zero at every nonreference vertex. Each vertex has exactly three incident days. The local signed triple at days a,b,c must be proportional to (b−c,c−a,a−b). All entries of that triple are nonzero. A shared path edge fixes the next scale, so the annihilator has dimension one and every coefficient is necessary. In particular M has full column rank. Removing any one event leaves a nonsingular square nuisance matrix. This conclusion is for unrestricted slopes.

More explicitly set the path weight f₁=1 and propagate

    f_i = f_(i−1) (r_(i−1) − s_i)/(r_i − s_i).

Interior spoke weights are f_(i−1)−f_i. The two left weights sum to −1 and have first moment −r₁. The two right weights sum to f_(m−1) with moment r_(m−1) f_(m−1). Therefore

    L = |w_probe| / ‖w‖₁,    δ=P L.

Indeed the dot product with w proves the lower bound. A residual P L sign(w_probe) sign(w) has the needed dot product and attains it, since the orthogonal complement of w is exactly the image of M. Any invertible affine change of the day coordinates preserves this image. [Exact checks](exact.py) also solve directly for clocks producing this residual.

For F, f_i=3^(i−1), both left magnitudes are 1/2, and the right weights are (3,−2) times 3^(m−2). The path contributes (3^(m−1)−1)/2 to the absolute sum, the interior spokes 3^(m−2)−1. Thus

    L_F = 1/(5·3^(m−1)−1),   L_R = 2·3^(m−1) L_F.

Reflecting station indices to assign epochs preserves absolute weights under the induced edge permutation, reversing the path orientations. It changes the probe coefficient to the first right coefficient. It does not interchange source labels. For Z, consecutive absolute p differences decrease from m−2 to 1. Each interior ratio has magnitude |2(p_(i−1)−p_i)+1| at least |p_(i−1)−p_i|, and the left probe weight has magnitude (2m−1)/(2m). Therefore L_Z≤1/(m−2)!. Any local ratio is at most 2m, and any edge is at most m such steps from the probe. These observations already give log K/(m log m)→1 for K=max L/min L.

## Leading constant for the extremal ratio

**Theorem.** Across all permutations of the days, as m grows,

    max S ∼ 2e m^m,    min S → 2,    K ∼ e m^m,    S=1/L.

Normalize the probe magnitude to one. Follow the path from it through k local triples to a chosen coefficient. At each step, from incoming edge a to outgoing edge b with third edge c, the multiplier in magnitude is

    |day(a)−day(c)| / |day(b)−day(c)|.

All denominators are at least 1. The k numerator pairs are disjoint because each step consumes the incoming and the unused edge, leaving the outgoing edge for the next step. The sum of their distances is at most the sum of the k largest labels minus that of the k smallest, k(2m+1−k). By AM–GM the coefficient is at most (2m+1−k)^k. There are two edges at each depth 1..m and the probe at depth 0. Hence

    2 ≤ S ≤ U = 1 + 2 Σ_(k=1)^m (2m+1−k)^k.

The lower bound follows from signed balance at the left. At k=m the upper contribution is 2(m+1)^m. For k=m−j with j≥1, after division by m^m each term is at most exp(j+1)/m^j. The sum over these depths is O(1/m) by geometric summation.

Use schedule D in the [extension](extension.md). Its dominoes partition all nonprobe labels. Each denominator along either path to a terminal weight is one. Write the m numerator lengths as m+c_i. For odd m the first length is m+1, then the transitions from high to low have length m+2 and from low to high have length m, up to a unit correction at the last terminal. Thus Σ c_i=m+O(1). For even m the first length is m. Within each index j, the transition low to high has length m, up to a unit correction at the last terminal. From the high pair of j to the low pair of its successor j' the distance is m+2+2(j−j'). Successive indices differ by at most two. The differences telescope to 1 minus the final index, either 0 or −1. Again Σ c_i=m+O(1), with |c_i| uniformly bounded in both cases. Consequently each right magnitude divided by m^m has logarithm

    Σ log(1+c_i/m) = Σ c_i/m + O(1/m) = 1+O(1/m).

Both magnitudes are therefore asymptotic to e m^m. Together they attain the upper bound to leading order. Reflection D' moves one such coefficient to the probe, so S_D'→2. Dividing yields the claimed ratio. These schedules need not be exact finite maximizers or minimizers.

## Slope caps and numerical certificates

For per-hypothesis relative drift cap B, each slope difference has magnitude ≤2B. Conversely split any such difference equally with opposite signs. For w with Hᵀw=0,

    δ ≥ (|P w_probe| − 2B ‖Jᵀw‖₁)/‖w‖₁,    w≠0.

This follows by bounding the slope contribution in the dot product. The unrestricted value is a second lower bound. A feasible capped fit gives an upper bound. [The LP script](stress.py) uses rationalized solver marginals, repairs offset balance on one reference edge per station and checks capped primal fits after clipping. If the unrestricted clock witness respects caps it certifies equality. The [post hoc check](touch.py) reconstructs feasible primal vertices from tight rows by exact elimination for all positive-width intervals.

A shortcut for F follows from the two left readings, δ≥(P−4B)/2. In particular B=1 ms/day suffices for separation with either registered P. For P=48 and B=10, station 1 clock 64−20t and station 2 clock 36−8t in ms, all others zero, give residuals of magnitude at most 4 for every m≥2. Thus δ=4 exactly and the raw balls touch. This analytic witness was found after the numerical runs.
