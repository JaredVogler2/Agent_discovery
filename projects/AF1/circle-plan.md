# AF1 • Continuous optimal angle after the grid test

The predicted grid conflict failed. The observed circle grid favored 30° and showed the same radius at the side and with no third reading. Analytic exploration of the arc medians suggests a stronger design law. This is a separate, model-specific extension.

For the boundary Lipschitz model on the unit circle study every e from 0 to 0.05 and the continuous third angle θ. Reduce by symmetry to [0,π/2]. Predict no benefit exactly for measurements within e radians of either side (90° or 270°), including endpoints and singleton arcs at e=0. A duplicate reading at 0° or 180° also provides no benefit. Predict the unique optimum per quadrant solves

    2 sin θ − sin(θ/2) − sin((π+θ−2e)/4) = 0.

Prove global optimality, check continuity, monotonicity, and the asymptotic gain immediately outside a useless arc. At e=0,0.005,0.02,0.05 compare the analytic optimum, one near each nonside arc endpoint (distances 0.1,0.01,0.001 rad), exact arc endpoint, side, and angles in the primary grid against direct numerical arc optimization at ≥65,536 full-boundary points. Require absolute disagreement ≤10⁻⁷ or explain it. Compare limited e=0 case explicitly.

Additional exploratory prediction before any new calculations. For a convex footprint each of the front-to-rear arcs has one y extremum. If the baseline optimum has distinct constants, both arc endpoints lie strictly between them and both interior level crossings are transversal, then each arc should have a single useless subarc of **arclength** 2e, centered at a shape-dependent location. Derive its endpoints using the maximizing perturbation. Check hypotheses at e=0.02 for all 19 footprints and compare predictions to direct optimization at both subarc endpoints, center and points 0.02 arclength just outside wherever applicable. Use the same tolerance. No extension to finite-amplitude equilibrium claimed.
