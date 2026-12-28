# How much can independent crease corrections underestimate the repair of a rigid origami loop?

Methods draft, 28 December 2026. Possible venue *Mechanism and Machine Theory*. Authorship and external review pending.

## Abstract

Four individually flat-foldable vertices around a quadrilateral can prescribe incompatible motions on its sides. With folding modes specified, measure correction cost by the largest angular change of any crease ray in the plane. In a regular chamber with two contracting and two expanding transfers, independent vertex adjustments strictly underestimate the required correction. Doubling the independent optimum always suffices with the central face unchanged. This factor is attained even with free side lengths. Another family approaches one. For free lengths we bound the continuous optimum by a discrete cycle calculation with a quadratic interpolation allowance. Of 427 regular mixed synthetic examples, 424 were enclosed to within 1% of the independent cost.

## 1. From compatibility to repair

[Quadrilateral panel compatibility](https://arxiv.org/abs/2003.12896) and more general [polygon multiplier laws](https://arxiv.org/abs/2408.08816) express consistency through a product condition. Inverse design can also target [approximating a surface](https://arxiv.org/abs/2008.02349). Here a pattern and modes are given. We ask for the smallest directional tolerance admitting exact compatibility. A side must rotate by the same amount at both ends.

Number the vertices of one convex central panel clockwise. At each vertex start with the ray toward the predecessor, then list counterclockwise the ray toward the successor and two short free exterior rays. The sectors α, β, π−α, π−β ensure local flat-foldability. Work in the chamber

    0 < β < min(α,π−α).

Given incoming half-fold-angle tangent T, assign the four tangents T times (1,m,s,−sm), in one of two modes

    C   s=+1   m=−cos((α+β)/2)/cos((α−β)/2)
    S   s=−1   m= sin((α+β)/2)/sin((α−β)/2).

C contracts magnitude and S expands it. To check signs, put the planar unit rays at arguments 0, α, α+β, π+β. An unnormalized rotation quaternion for axis z and half-angle tangent q is (1,qz). The product on rays 1 and 2 equals the product of conjugates in order 4,3. Their scalar terms both equal 1−mT²cos α and their out-of-plane components are mT²sin α. In-plane equality reduces to

    1 + s exp(i(α+β)) + m [exp(iα)+s exp(iβ)] = 0,

which gives the two formulas. Normalizing gives local rotation closure for every finite T. With consistent fold signs, each outgoing tangent becomes the next incoming tangent. Thus a nontrivial motion on these branches requires and admits product m=1. Attach the side panels by their folds relative to the central panel. Local rotation closure makes the remaining corner panel orientations agree, and each vertex's axes meet there. This describes one ideal patch with free outer boundary. [Prior work](sources.md) establishes the underlying kinematic identities.

## 2. Angular budgets

Take two vertices of each mode so the product is positive. Define L as the sum of log |m| over vertices. Angles in the proof are radians. A repair has L=0. Let x,y,u,v be changes of the four ray directions in a common frame. Preserving local flat-foldability requires x+u=y+v. With p=y−x and q=u−y,

    (x,y,u,v)=(x,x+p,x+p+q,x+q),     (α′,β′)=(α+p,β+q).

A budget t bounds the magnitudes of all ray changes. The independent optimum I allows each vertex its own directions subject to the local equality and L=0. The loop optimum J adds yᵢ=xᵢ₊₁, including wraparound, and positive-length closure. The fixed optimum K holds the central panel unchanged in its original frame.

**Theorem 1.** Suppose the initial panel is incompatible and

    4I < min over all vertices of {β, α−β, π−α−β}.

Then I < J ≤ K = 2I. These inequalities remain true if J additionally requires the original side lengths. The ratio J/I reaches two and, with adjustable lengths, has infimum one.

**Proof.** The range of x,x+p,x+p+q,x+q is |p|+|q|. Centering this range gives the independent feasible set |p|+|q|≤2t. The stated margin keeps every change up to budget 2I in the regular chamber. For

    F(α,β)=log sin((α+β)/2) − log sin((α−β)/2),

the S contribution is F(α,β) and C is −F(π−α,β). Directly,

    F_α=−sin β/(cos β−cos α),   F_β=sin α/(cos β−cos α)>|F_α|.

Both log contributions decrease in α. In β, S increases and C decreases. For either sign of the objective the unique optimal sector change is p=0, q=±2t with sign favoring that mode. Trading any nonzero p toward zero for the same amount of favorable q strictly improves by derivative dominance along the segment. Spend the remaining budget on q.

Choose d=−sign L_initial. Independently maximizing dL gives a strictly increasing continuous scalar function up to the margin limit. Its first zero gives I, using q=2dt for S and q=−2dt for C. A zero strictly before one quarter of the initial minimum margin certifies the assumption. At I every vertex must reach its own maximum. Its first two rays must both shift by −q/2. At a mode switch the shared edge would have to move both ways. Compactness of the shared direction box and continuity also rule out approach to I. With the face fixed x=y=0, so |q|≤t and twice the independent budget is necessary and sufficient. This preserves any specified original lengths.

**Closure with free lengths.** Sharing directions changes each interior angle by yᵢ−xᵢ. The sum stays 2π and all angles stay strictly between zero and π. Draw successive supporting lines of a unit circle with those orientations. Adjacent tangents meet at the specified angles and side i to i+1 has length cot(α′ᵢ/2)+cot(α′ᵢ₊₁/2)>0. Thus every shared direction choice inside the chamber admits a closed central face. Vertex translations and length changes carry no cost.

## 3. Sharpness

**Attaining two.** Use adjacent pairs S,C. In each pair take (A,b−ε) and (π−A,b+ε). The pairs may use different A,b, with positive ε common to both and the minimum margin greater than 2ε. The independent optimum is ε/2 by equalizing β within each pair. Fixing the center achieves ε.

Hold the shared edge shift z of a pair fixed. For S with incoming shift x, the largest q is t−max(x,z). The best contribution occurs at x=z. Below z it increases with x as α′ decreases. Above z it decreases because β′ also decreases and its derivative dominates. For C with outgoing shift y the smallest q is −t−min(z,y). Its best contribution occurs at y=z by the same derivative comparison. The pair total is at most

    F(A,b−ε+t−z) − F(A,b+ε−t−z).

This is strictly negative for t<ε. Neither pair can cancel the other. Therefore J=ε even with free lengths.

**Approaching one.** Take a square, modes C,C,S,S and β=(π/2−3ε,c,π/2−5ε,c), with c=35° and ε small. At t=ε/2 take outgoing shifts (t,−t,−t,t), incoming shifts inherited from the previous vertex and third-ray shifts (−t,−t,t,t). The local equality keeps fourth-ray shifts within budget. Vertices 1 and 3 retain right angles and attain the same β. Vertices 2 and 4 retain c and their interior angles stay complementary. The two cancellations yield L=0.

Write R(b)=F(π/2,b)=log tan(π/4+b/2) and r=2I/ε≤1. At the independent root,

    R(π/2−(3+r)ε) − R(π/2−(5−r)ε) = R(c+rε) − R(c−rε).

The right side vanishes in the limit. The left side differs from log((5−r)/(3+r)) by a term tending uniformly to zero for r in [0,1], since R(π/2−w)=log cot(w/2). Hence r→1 and 1<J/I≤1/r→1. The witness uses adjustable lengths. It need not be optimal.

![Alternating square and mixed case bounds](figure.png)

**Figure 1.** Left, rotating the exterior rays to β=35° restores compatibility at cost 4°. Independent vertex corrections permit 2°. Right, ratio interval midpoints and bounds for the mixed tests. Many intervals are narrower than the plotted line.

## 4. Bounding the continuous optimum

With fixed shared changes x,y the feasible q interval is [−t−min(x,y), t−max(x,y)]. Choose the endpoint maximizing d times the local log contribution. Let H(t) maximize the sum over the four shared directions in [−t,t]. When H≥0 the segment from the original setup to a maximizing correction contains a zero by continuity, with positive-length closure throughout. H starts negative and increases strictly in the regular range since additional exterior shifts are feasible at unchanged side directions.

Restrict each side direction to a uniform grid of N intervals of step h=2t/N. For each pair of consecutive choices compute the best local score. Maximize the sum along a closed path by dynamic programming, yielding H_N. Let Mᵢ bound the absolute second derivative of the **positively signed log term** of d log |m| with respect to its half-angle argument. This term uses (α′+β′)/2 for d=1 and (α′−β′)/2 otherwise. Use the largest sec² for C or csc² for S over the nominal argument ±t, by the local diamond.

**Theorem 2.** For free lengths in the regular range,

    H_N ≤ H ≤ H_N + h² Σᵢ Mᵢ / 8.

Round every optimizing side direction to an adjacent grid point, rounding up when its fractional cell coordinate exceeds the **same** uniform threshold. Each side remains unbiased and ordering is preserved. Thus the selected min or max in q also stays unbiased. Between threshold outcomes all rounded sides move in the same direction by either zero or h. The changes y−x and q therefore each span at most h. Either corrected half-angle spans at most h and has variance ≤h²/4. Taylor expansion about the mean bounds the loss on a concave log term by half its curvature bound times the variance. A negative log term is convex and incurs no expected loss. Sum and take the best grid realization to obtain the bound.

The error tends uniformly to zero on compact regular budgets. Strict sign change about J then permits arbitrarily tight brackets. A negative upper score bound at a proposed lower endpoint proves infeasibility there, and a positive grid score at the proposed upper endpoint proves feasibility. Only the continuous feasible set needs to grow monotonically.

## 5. Numerical checks

The [initial plan](protocol.md) preceded testing. The [continuous extension](continuous-plan.md) followed the primary results and used the same panels. The [reviewer](review.md) received the cases before results, checked thresholds by a tangent quotient and gave a separate pair inequality. The tests target implementation errors. There is no population sampling.

For the [817 cases](cases.csv) we used nine shifts per ray at each grid-test budget with integer indices enforcing the local equality. The shared search maximized and minimized the cycle score. All 81 zero-offset controls were compatible. All 243 sharp constructions had independent cost ε/2, negative shared-grid maximum at ε/2, 0.75ε and 0.99ε, and zero maximum to tolerance 10⁻¹⁰ at ε. The smallest below-threshold log margin was 0.0005095. Across seven lower constructions the witness-to-independent ratio fell from 1.33636 at ε=4° to 1.00533 at ε=0.0625°, meeting the 1.02 target. Direct rotation checks used corrected rays, linear vector balance for m and quaternion products at T=0.1, −0.3 and 1. Tested repairs had maximum kinematic residual below 5.7×10⁻¹⁴ and unit-incircle face closure residual below 1.7×10⁻¹⁵.

The mixed grid used α=(72°,96°,88°,104°), each β chosen independently from 20°,35°,50° and all six mode orderings. Of 486 cases, 59 did not meet the margin test and remain outside the cost analysis. The remaining 427 excluded zero on the nine-choice shared grid at I and bracketed zero at 2I. The smallest exclusion margin was 0.0005875. Discrete checks alone cannot exclude continuous solutions.

For the continuous follow-up the solver proposed endpoints using 8 and 32 intervals. All sharply solved cases agreed with their numerical brackets and the lower witnesses were consistent. The 8-interval median proposed width divided by I was 0.00331, falling to 0.000208 at 32. Separate outward arithmetic verified the mixed 32-interval endpoints. An [integer recheck](arithmetic.md) bounded sine and log by series and recomputed the scores with fixed-point padding.

|Mixed endpoint result|Count out of 427|
|---|---:|
|Verified width below 0.01 I|424|
|J/I strictly above 1.5|375|
|J/I strictly below 1.5|51|
|Unresolved at 1.5|1|

The 95% width target passed, with maximum normalized width 0.02263. The median ratio lay between 1.86827 and 1.86832. These statistics describe this choice of angles and modes only.

**Separate threshold check.** After the counts above were known, the reviewer [registered a targeted test](threshold-plan.md) for the unresolved case 780. At a trial budget below 1.4999999 times I, a [positive lower grid score](threshold.txt) established feasibility. This resolves the split as 375 above 1.5 and 52 below.

## 6. Limits

The proofs concern a prescribed branch of one ideal quadrilateral patch. Cases near singular angles may cross into other modes. Outer boundaries, thickness, vertex placement costs, contact, elastic energy and extra panels sharing exterior rays can change the feasible set. The factor-two witness preserves any central lengths, but the continuous grid bound and near-one construction allow lengths to change. Fixed vertex positions, multiple loops or collision-free deployment require further checks. No hardware was built or tested.

[Searches and references](sources.md) · [Independent review](review.md) · [Scripts and reproduction](README.md)
