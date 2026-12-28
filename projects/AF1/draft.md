# Where does one more contact-angle reading reduce horizontal force uncertainty?

*Mathematical methods note. Candidate venue after experimental validation and fuller prior-art review: Langmuir.*

## Abstract

A third contact-angle reading at the side of a circular drop can add no information about horizontal force. When the unknown cosine perturbation has a unit slope bound in arclength and each reading has error at most e, the entire arc within e radians of the side is redundant on a unit circle. At e=0.02, the optimal third normal direction is 32.45° from front or rear. The worst-case force error falls by 11.15%. On more general convex boundaries, an explicit crossing condition gives a redundant interior interval of arclength 2e on each half. Under linearized capillary equilibrium, the same circular drop needs no third reading anywhere. A predicted 5% two-way penalty for choosing the other model’s preferred angle failed on 18 noncircular synthetic footprints. These results concern the specified local readings and models, without a physical instrument calibration.

## Design

Prior work links [retentive force to contact angles and shape](https://doi.org/10.1006/jcis.1995.1130) and [simulates sliding with hysteresis](https://doi.org/10.1016/j.jcp.2009.07.034). For circular equilibrium footprints [De Coninck et al.](https://doi.org/10.1103/PhysRevE.95.052805) give a first-order factor π/2 relating force to the front/back cosine difference. We ask an information question. If the horizontal force must be estimated from noisy local readings, which additional position reduces its worst-case error?

Measure a normalized infinitesimal perturbation u of 1−cos(contact angle) at outward normal directions 0° and 180°, with additive errors bounded by e. Specify the third position by its **outward normal**, not a camera azimuth or polar angle from the center. Integrate F = ∮u dy counterclockwise, omitting the common tension and sign convention. The minimax radius is the smallest achievable worst-case absolute force error. With symmetric convex uncertainty it equals the largest F under readings zero, since a pair of opposite fields can give these same readings. The [proof](proof.md) supplies both the lower bound and estimator.

The [primary design](protocol.md) compared the 22 remaining multiples of 15° on the unit circle and 18 noncircular footprints of area π. They are images of the unit disk under f(z) = a(z+c zⁿ), a = (1+n|c|²)⁻¹ᐟ². The exponent is 2, 3 or 4, n²|c| is 0.4 or 0.8, and the phase of c is 30°, 60° or 90°. Each boundary is strictly convex. The primary error was 0.02, with sensitivities 0.005 and 0.05. These are normalized design numbers. They cannot be read as degrees of contact-angle error.

## A boundary-only guarantee

First allow all absolutely continuous perturbations satisfying |du/ds| ≤ 1 with s arclength. If Iⱼ are successive arcs between readings, the minimax radius is

    min over cⱼ  Σⱼ ∫ over Iⱼ |y−cⱼ| ds  +  e Σⱼ |cⱼ−cⱼ₋₁|.

For two or three arcs the second term is twice e times the range of the levels. At zero error one simply takes a median height on each arc. At positive error the extrema are pulled inward. This allows estimation without predicting a particular shape of the unknown angle field.

The [analytic extension](circle-plan.md) followed inspection of the primary grid. Suppose the two optimal levels before adding a reading are distinct, strictly bracket both endpoint heights, and each cuts its arc twice transversally. Then the maximizing field on the upper arc rises at unit slope from +e, falls at unit slope between crossings, and rises again to −e. Denote arclength to the first crossing by a. The maximum remains feasible with another zero reading exactly when the new location lies in the interior subarc [2a,2a+2e] or repeats an endpoint. On the lower arc both signs reverse. The maximizing field is unique, so every other interior reading strictly improves the guarantee. For a derivative bound M, the redundant interval has length 2e/M under the corresponding crossing conditions.

All 38 arcs met these conditions at e=0.02. Compared with direct numerical minimization at 65,536-point resolution, the radius at each proposed endpoint and center differed from baseline by at most 3.71 × 10⁻⁹. Moving 0.02 arclength beyond either endpoint improved the radius by at least 0.0001235. Among these shapes the center normal shifted up to 11.24° away from a side normal. A fixed 90° reading can therefore behave differently from the redundant interval on a skewed footprint.

## Unit-circle decision

On a unit circle the redundant interval is centered exactly at the side. For errors from 0 to 0.05 the unique optimum in the first quadrant solves, in radians,

    2 sin t = sin(t/2) + sin((π+t−2e)/4).

It decreases continuously with e. The other quadrants follow by reflection. At distance x just outside the redundant interval, the gain starts quadratically, with leading term cos((π/2−e)/2) x²/2. See [the derivation](proof.md) and [numerical checks](circle.txt).

| e | Best angle from front | Best radius | Front and rear only, or with side |
|---:|---:|---:|---:|
| 0 | 32.781° | 1.46202 | 1.65685 |
| .005 | 32.700° | 1.47708 | 1.67098 |
| .020 | 32.453° | 1.52205 | 1.71314 |
| .050 | 31.954° | 1.61104 | 1.79649 |

![Circle gain by reading position and inactive intervals on an asymmetric footprint](figure.png)

*Figure 1.* Panel A shows the gain relative to two readings in the boundary model. The dot marks the continuous optimum at e=0.02. Panel B uses footprint 12, selected for the largest displacement of an interval center from the side. Green points mark existing readings, crosses mark sides, and orange segments mark the redundant intervals at e=0.02.

## Does capillary equilibrium change the recommendation?

The extremal Lipschitz fields can have corners and need not arise in a physical drop. We therefore also solved the pinned small-slope problem −Δh = P+gₓx+gᵧy with h=0 along the contact line. Perturb pressure and both components of the in-plane load about a resting unit-pressure solution, with an overall small scale restoring the small-slope limit. Writing b₀,bₓ,bᵧ for inward derivatives of unit-forcing solutions, the normalized perturbation is u=b₀(p b₀+v bₓ+w bᵧ). By integration by parts F=V₀v where V₀ is the resting unit-pressure volume. Solving a three-reading linear system gives the error radius from the sum of absolute measurement weights. The [proof](proof.md) checks realizability of finite tangent coefficients by positive pinned graphs for sufficiently small perturbations.

On the unit circle the two opposed readings already give radius πe. The field proportional to the horizontal normal component attains this bound and has magnitude at most e everywhere, so no third reading improves it. With two readings, force was unbounded in the unrestricted tangent space on 14 of 19 shapes. Holding pressure fixed reduced this to six. Specifying a purely horizontal load removed all unbounded cases. These infinite radii concern unbounded tangent coefficients, not unlimited physical forces.

At e=0.02 the best boundary-model grid position reduced radius by 11.10–14.34% relative to the better side across the 19 footprints. The best of the four diagonals was within 4.95% of that optimum when improvement is measured relative to the diagonal radius. Under equilibrium, optimizing over the grid improved upon the better side by at least 5% on seven shapes, reaching 20.49%. All selected equilibrium extremizers stayed inside the unit derivative bound, with maximum sampled derivative about 0.178 at the primary error. This checks those particular fields only.

The registered conflict criterion required every angle within 0.1% of either model's optimum to cost at least 5% in the other model, in both directions. **No noncircular shape satisfied it at any tested error.** Choosing the angle that minimizes the larger relative cost yielded a worst penalty of 2.15% or less on this grid. This does not guarantee a small penalty on untested shapes or under different priors.

## Reliability and limits

Across 418 nominal three-point designs, the [independent reviewer](review.md) used polygonal linear programs and harmonic extension instead of the arc formula and disk Poisson construction. Maximum absolute differences were 1.15 × 10⁻⁵ for the boundary model and 5.0 × 10⁻¹¹ for equilibrium. Area and force identities were accurate within 3.1 × 10⁻¹⁵ in the primary numerical integration. Increasing nominal arclength quadrature resolution from 4,096 to 16,384 points changed boundary radii by at most 2.18 × 10⁻⁶. The nearest equilibrium decision to the 0.1% cutoff was about 3.26 × 10⁻⁵ in relative radius away, larger than the independent discrepancies. These checks concern numerical implementation. They provide no estimate of real drop behavior.

Real readings can average an arc, share calibration bias, or represent different angular errors at different baseline slopes. Volume restrictions, normal gravity, finite inclination and depinning are outside this calculation. An experimental test would need known footprint geometry, synchronized local slopes and an independent horizontal-force measurement. The analytical reading positions should be used only with a justified error and field model.
