# AF1 • Where should one more contact-line reading be made?

Before numerical tests. Mathematical synthetic design. Literature and derivation only. A local measurement refers to one point of known outward-normal direction, not the average or extremes returned by an imaging instrument. No data from physical drops. Compare two model classes using the same measurement error and linearized horizontal force.

## Geometry, unknown and measurements

Image of the unit disk by f(z)=a(z+c zⁿ), a=(1+n|c|²)^(-1/2). Include unit circle (c=0) and all 18 combinations n=2,3,4, phase of c = 30°,60°,90°, n²|c| = 0.4,0.8. Area π. Convexity should make every specified outward-normal angle unique. Front and rear readings at normal directions 0°,180°. Add one point at one of the other multiples of 15° through 345°. Compare with the better of the two side points 90°,270°, and separately the best of the four 45° diagonals.

Let u be an infinitesimal perturbation of 1−cos(contact angle), scaled by a common small factor. Force functional F=∮u nₓ ds=∮u dy for counterclockwise orientation, up to tension and sign. Each point reading has independent bounded error of magnitude at most e=0.02 in normalized units. The loss is worst-case absolute error in F, optimized over estimators. Equivalently for symmetric linear convex models compute the largest |F| compatible with readings zero. Sensitivities e=0.005 and 0.05 and noiseless Lipschitz comparison at e=0. No claims about numerical tolerances of an actual device.

## Model 1, boundary information

Admit every absolutely continuous u with |du/ds|≤1. Derive the minimax radius using one constant per arc between readings and a penalty for changes of constants at noisy measurements. Check whether the circle's side reading gives **zero improvement** at e=0. Predict on the circle at e=0.02 a non-side reading reduces radius by ≥5% relative to either side. Compare the front/rear baseline to all designs. No use of arbitrary boundary fields as physical drop solutions.

## Model 2, equilibrium restriction

On the same footprint take a pinned graph with zero boundary height and −Δh=P+gₓx+gᵧy. Linearize at infinitesimal resting pressure with zero g. Write h₀,hₓ,hᵧ for solutions with unit forcings 1,x,y and bⱼ for their inward normal derivatives. Since 1−cos θ ≈ |∇h|²/2, use u=b₀(p b₀+v bₓ+w bᵧ), where p,v,w are unknown perturbation coefficients and a common small scale is suppressed. Use an unrestricted three-parameter tangent space, no Lipschitz prior. Check F=v∫h₀ by direct numerical quadrature and analytically. No fixed volume, independent pressure and two in-plane load components, no normal-gravity term. Check realizability of the extremizing tangent fields via the pinned Poisson solutions. For each selected best point of this model report whether its worst-case perturbation stays within the first model's derivative bound. A tangent-space comparison can remain useful if models are not nested but state any difference explicitly. Test sensitivities to setting w=0 (load direction known) and to calibrating p=0 separately. Treat near-singular designs carefully. Ties and unidentifiable force directions must not be resolved by imposing a hidden prior.

## Comparison and falsification

For each footprint and model report all candidate radii. Define near-optimal as within 0.1% of the smallest. A conflict requires **every** near-optimal Lipschitz candidate to incur ≥5% extra radius under the equilibrium model compared with its own best point, and every near-optimal equilibrium candidate to incur ≥5% extra under the Lipschitz model. Predict at least one conflict at e=0.02 among the 18 noncircular cases. Failure of this prediction leaves separate conditional designs only. Also report the best common compromise minimizing the maximum of the two relative radii. Repeat at both positive sensitivity errors. Counts describe this deterministic grid only.

Supply unscored footprint parameters before outcomes. Use numerical arc optimization with refinement (at least 4,096 then 16,384 points per full boundary or equivalent accuracy), cross-check by a separate method, and revisit decisions ambiguous at 10⁻⁴ relative precision. Require area and three force identity checks within 10⁻⁸ on every shape. Repeat the literature search.
