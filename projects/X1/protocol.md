# X1 • A sharp repair factor for one four-crease loop

28 December 2026. Analytic candidates derived after surveying prior work. No numerical pattern tests yet. Goal is a worst-case minimax correction result, not the established fold-angle product rule. Synthetic geometry only.

## Geometry and metrics

One convex quadrilateral central panel. Number vertices clockwise 1–4. At each vertex list rays counterclockwise starting toward the predecessor, then toward the successor, then two short free exterior creases. Sectors α,β,π−α,π−β ensure flat-foldability locally. Keep the folding mode at each vertex fixed. For a half-fold-angle tangent t on ray 1, the four half-angle tangents are t times (1,m,s,−sm), where

    s=+1 (C), m=−cos((α+β)/2)/cos((α−β)/2),
    s=−1 (S), m= sin((α+β)/2)/sin((α−β)/2).

Work in 0<β<min(α,π−α), where C contracts and S expands. Use exactly two of each mode. Check rotation products explicitly. A nontrivial compatible motion on this branch requires product m=1 and consistent shared axes. We test kinematic compatibility for finite fold rotations, not global collision avoidance, thickness, self-folding or manufacturability.

Cost is the largest absolute change of any crease ray direction in the plane in a common frame. At a vertex call changes x,y,u,v in ray order. Preserve local flat-foldability via x+u=y+v. Thus α changes by y−x and β by u−y. Shared side directions impose yᵢ=xᵢ₊₁. Central side lengths can adjust, but the perturbed polygon must close with positive lengths. Compare δ_ind relaxing the shared directions and geometry while enforcing product closure, δ_loop sharing directions, and δ_fixed holding central panel unchanged in its original frame. For the main theorem assume 4δ_ind is strictly less than every initial β, α−β and π−α−β. The bound targets the regular chamber, excluding branch crossings.

## Conjectures

* For incompatible panels in this chamber δ_ind < δ_loop ≤ δ_fixed = 2δ_ind, with lower ratio infimum one. Derive the exact independent test, sign-correct transfer relation, and positive-length closure. Preserve the upper bound even under specified original central lengths. A single analytical counterexample in scope defeats the corresponding statement.
* Sharp family, one-based pairs (1,2),(3,4). Modes S,C,S,C. Set α within each pair to A,180°−A and β to b−ε,b+ε. A,b may differ between pairs. Predict δ_loop=ε and δ_ind=ε/2. Prove despite arbitrary shared shifts. Check all A₁,A₂∈{65,90,110}°, b₁,b₂∈{20,35,50}°, ε∈{1,3,4}°. No numerical tolerance needed to establish the analytical lower bound.
* Lower family, modes C,C,S,S, all α=90°, β=(90°−3ε,35°,90°−5ε,35°). Predict a shared repair costing ε/2, and (ε/2)/δ_ind→1 as ε→0. Check ε=4°,2°,1°,0.5°,0.25°,0.125°,0.0625°. Predict final ratio <1.02. No assertion that ε/2 is optimal in this family.

## Verification and controls

At each tolerance t in {δ_ind,0.75ε,0.99ε,ε} for the sharp family and ε/2 for the lower family, search the uniform 9-point angular grid −t,−3t/4,…,t for each of x,y,u,v satisfying the local equality by exact index, cycle over shared edges by enumeration or dynamic programming. Evaluate extrema of the log of absolute product. Require negative maximum (<−1e−10) for the sharp family below ε and zero within 1e−10 at ε. At ε/2 for the lower family require bracketed zero and an exact witness. Compare local extrema computed independently over all admissible lattice moves with the continuous independent formula within 1e−10. Verify fixed-face and explicit shared repairs with corrected ray directions, positive edge lengths (e.g. tangential polygon), and a second evaluation of compatibility using quaternion rotation products around all four local vertices and propagated half-angle tangent from initial values 0.1, −0.3 and 1. Require normalized residuals below 1e−9. Include zero-ε compatible and uncorrected incompatible controls. Registered grid checks test proposed formulas, not exhaustive proof over continuous angles.

As a mixed-geometry stress test include every mode ordering with two of each, α=(72°,96°,88°,104°), βᵢ∈{20°,35°,50°} independently. Retain all records and report exclusions by the main theorem margin or exact compatibility. For regular incompatible ones verify the independent and fixed-face solutions and check the angular-grid extrema at δ_ind exclude zero, and at 2δ_ind enclose zero within 1e−10. The grid gives sufficient witness bounds via continuity, not a general optimum algorithm. No real-world success rate or independent holdout is claimed.
