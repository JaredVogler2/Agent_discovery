# AF2 • Balancing stiffness variation against bending-center migration

28 December 2026. Literature and preliminary symbolic analysis only. Synthetic planar benchmark. Existing work treats pitch from dimensional errors and loading position. We isolate a common spatial thickness ramp. Same flexible volume and nominal force curve matter, so compare offsets within a layered opposed parallel-leaf family. Crossed hinges and real folded mechanisms have different constraints and are outside this benchmark.

## Model

Use length 1, E=1, unit total out-of-plane width. A rigid shuttle driven horizontally at its reference point has displacement (D,Z) and clockwise rotation φ. Eight equal-width independent leaf groups form the full factorial of horizontal position X=±B, vertical midpoint Y=±m and direction s=±1. Each straight vertical leaf runs from Y−s/2 to Y+s/2 at X. Layers can be mirrored in depth to avoid overlap and modeled out-of-plane couples. Supports and shuttle are ideal, with no material, assembly or clearance cost. With t∈[0,1] from fixed to moving clamp, local bending thickness is

    T(t)=h[1+g_x X+g_y(Y+s(t−1/2))+ε_i].

The gradient uses undeformed coordinates. ε_i is an independent fractional offset per group. Only the leaf thickness changes. Use the small-rotation von Kármán beam energy after eliminating longitudinal displacement, per unit width

    G=min_w  (1/2) ∫ (T³/12) (w′)² dt + (A+(1/2)∫w²dt)²/(2∫1/T dt),
    w(0)=0, w(1)=s tan φ, ∫w dt=U,
    U=D+X(cos φ−1)+(Y+s/2) sin φ,
    A=s[Z−X sin φ+(Y+s/2)(cos φ−1)].

Here w is transverse slope. Analyze only stable local equilibria near zero gradient. Linear control drops the quadratic slope contribution to axial extension. Define F, N, P as derivatives with respect to U,A and the upper slope argument, respectively. At Z=φ=0 torque per group is (Y+s/2)F−s X N+s P. Define e as total restoring torque divided by total horizontal force at this position. Determine when its gradient derivative controls free parasitic rotation under centered drive. Check tangent positivity including free vertical adjustment.

## Predictions and tests

1. In linear theory predict ∂e/∂g_x=0 and ∂e/∂g_y=3m²−1/4 at zero gradient. Expect the balanced offset m=1/√12 to cancel all first and second gradient terms by opposing orientation and parity. Verify the finite-gradient scaling, including simultaneous gradients. Compare m=0 and .50. At zero imperfections predict identical nominal F(D) and flexible material for all three.
2. Primary nonlinear prediction is a residual ∂e/∂g_y at the balanced geometry of order exactly (D/h)^4 as D/h→0, not order two. Seek the leading coefficient analytically. Predict no constant m cancels this term and the linear coefficient together. At the registered strokes with 0<D/h≤.50 require |∂φ/∂g_y| of the balanced geometry at most .02 times that of m=0, plus identical nominal centered translation under the same force. A lower-order residual, an unstable point or a failure of this ratio fails the nonlinear prediction. Keep larger strokes as sensitivity. Exact gradient cancellation throughout an interval is a separate, stronger target.
3. Use design.csv. Evaluate the exact nominal e derivative and tangent stiffness via analytic beam response or differentiation of the minimized energy. Check by independent computation at all strokes, at least the e derivative, target absolute error 10⁻⁶. Test prescribed finite gradient pairs in the linear model and nonlinear model via the actual e at Z=φ=0, not by extrapolating derivatives. Report differences, including possible departures at high load. Check whether the vertical reaction vanishes for these pairs. Compare the per-unit-SD root-sum-square first-order free rotation sensitivities to ε_i at D/h=.25,.50,1 with both gradients zero. No distributional or fabrication accuracy claim.
4. Use two numerical resolutions and report adverse diagnostics. The constitutive model is geometrically approximate. No prototype, material safety, or general fabrication recommendation. Repeat prior-art search on any proposed cancellation result.
