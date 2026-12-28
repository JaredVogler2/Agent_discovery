# Four terminal-speed targets distinguish a small drag-exponent change in a bounded falling-sphere model

## Abstract

Unknown liquid density and leading inertia can mask a changing drag exponent even when the wall correction is a common multiplicative factor. In a synthetic inverse falling-sphere design, any three speed targets permit exact matching at exponents 0.99 and 1.01 against a Newtonian exponent of one. One fixed quartet separates both alternatives under independent bounded density-equivalent errors of 0.003 kg/m³. On a 0.001 exponent grid it first separates departures of 0.005 in either direction. Even every speed in the prescribed interval fails to separate smaller grid departures. Allowing a small unmodeled speed-dependent contribution removes this guarantee at 1%. No instrument or liquid was tested.

## Question and physical assumptions

[Falling-sphere wall and inertia corrections](https://doi.org/10.1122/1.549308), [wall effects in power-law fluids](https://doi.org/10.1016/S0377-0257%2800%2900189-0) and [finite Reynolds number settling](https://doi.org/10.1016/0377-0257%2894%2980037-5) motivate a model-discrimination test. We vary sphere density at fixed radius and confinement. We ask which density would be required to realize a prescribed terminal speed. This inverse observation assumes sufficiently fine density choice or interpolation. Ordinary measurements with a few fixed-density balls do not supply it automatically.

Write x for speed divided by a reference speed, 1/8≤x≤1. Model the required sphere density in kg/m³ as

    Dₙ(x) = ρ + A xⁿ + B x²,
    990 ≤ ρ ≤ 1010,   80 ≤ A ≤ 120,   0 ≤ B ≤ 5.

Here ρ is liquid density, A includes a speed-independent confinement factor, and B allows a leading quadratic inertial term. At radius 1 mm, reference speed 3 mm/s and gravity 9.81 m/s², the unconfined Stokes relation A=9μU/(2ga²) gives μ≈0.073 Pa s at A=100. At ρ=1000 the corresponding diameter Reynolds number is about 0.083. A first correction proportional to 3Re/16 would contribute about 1.55 kg/m³ at x=1. These numbers motivate the order of magnitude only. The box is a design assumption, including the freedom to change B independently of ρ. The exponent describes an effective drag law. No inversion from that exponent to a material's rheology is established.

## Observation overlap and a limit for triples

Each hypothesis chooses its own constant nuisance parameters across all speeds. Write the difference from the exponent-one curve as

    d(x) = c + A xⁿ − L x + e x².

Then |c|≤20, |e|≤5 and both A and L are in [80,120]. These differences are attainable by choosing densities 1000±c/2 and quadratic terms 2.5±e/2. At targets X let δ be the minimum over this box of max |d(x)|. With absolute errors bounded by ε, guaranteed separation is equivalent to δ>2ε. Otherwise the two predictions' pointwise midpoint can be reported under either hypothesis.

For any three distinct targets t₁,t₂,t₃, interpolate f(x)=xⁿ by

    p(x)=f(t₁)+s(x−t₁)+M(x−t₁)(x−t₂),

where s and M are the first and second divided differences. For 0.99≤n≤1.01, direct endpoint bounds on f/x and its derivatives give

    |f(x)−x| < 0.022,   |f′(x)−1| < 0.012,   |f″(x)|/2 < 0.042.

For the slope bound f′ is monotone in x, with endpoints n and n·8^(1−n), the latter decreasing in n on this interval. The curvature bound uses 1.01×0.01×8^1.01/2. By the divided-difference mean value theorem |s−1|<0.012 and |M|<0.042 independently of spacing, including arbitrarily clustered triples. The coefficients p₀,p₁,p₂ in ordinary powers therefore satisfy

    |p₀| < 0.022+0.012+0.042=0.076,
    |p₁−1| < 0.012+2×0.042=0.096,    |p₂| < 0.042.

Choose A=100, L=100p₁, c=−100p₀ and e=−100p₂. All satisfy the boxes, and d vanishes on the triple. Repeated targets can be augmented to three distinct nodes. Thus even noiseless observations at three prescribed speeds need not discriminate these hypotheses.

## A common quartet

For the [registered](protocol.md) targets use this signed contrast

    X = (1/8, 5/16, 3/4, 1),   w = (−1/5, 4/11, −3/10, 3/22).

The weights sum to zero, annihilate x and x² and have absolute sum one. Consequently δ≥80|Σ wᵢ xᵢⁿ|. The [rational arithmetic audit](rational.py) brackets each fractional power by checking integer powers at both endpoints. At n=0.99 and 1.01 this gives respective lower bounds 0.012476 and 0.012260 kg/m³. Both exceed 2ε=0.006. Thus four targets are necessary and sufficient for this paired guarantee. At 0.995 and 1.005 the same contrast gives lower bounds 0.006211 and 0.006157.

## Grid comparison and continuum in speed

For n=1±k/1000 with k from 1 to 50, linear programming minimizes a common absolute discrepancy over the parameter box. For a model discrepancy bounded by h(x) per curve replace each absolute difference by max(0,|d(x)|−2h(x)). Feasible parameters bound the minimum from above. Any signed weights of absolute sum one give a lower bound by minimizing the weighted sum over the box and subtracting Σ2|wᵢ|h(xᵢ), with zero also a lower bound. This permits checking approximate solver solutions directly. Interval evaluations at 40 digits with a numerical conversion allowance of 10⁻¹² gave brackets narrower than 2.1×10⁻¹² across the scan. No classification was unresolved or reversed after first detection.

| Targets and nuisance restrictions | First lower n | First higher n |
|---|---:|---:|
| Fixed four | 0.995 | 1.005 |
| Equally spaced four | 0.994 | 1.006 |
| Uniform 225 speeds | 0.995 | 1.005 |
| Fixed, known ρ | 0.998 | 1.002 |
| Fixed, B=0 | 0.999 | 1.001 |
| Fixed, known ρ and B=0 | 0.999 | 1.001 |
| Fixed, B up to 10 | 0.995 | 1.005 |
| Fixed, h(x)=0.02x² | 0.984 | 1.016 |

For k≤4 use the [225-speed ambiguity witnesses](bounds.csv) even between grid nodes. For these witnesses |d″|≤120×1.05×0.05×10+10<74. The linear interpolation remainder on a cell of width 1/256 is bounded by 74/(8×256²). Adding this to each witness's maximum absolute nodal value bounds all eight suprema below 0.005157. The [rational check](rational.txt) verifies these bounds directly. For instance at n=1.004 approximate parameters (c,A,L,e)=(0.05934,80.2723,80,−0.33659) mask the entire speed range. Use the exact fractions in the table for verification. No alternative choice of speed locations can improve the first detectable **grid** departure.

![Grid separations and a continuous-speed ambiguity witness](contrast.png)

*Figure 1.* Left, separation for positive exponent changes with straight lines joining sampled points. Right, a pair whose signed difference remains in the overlap strip at every speed. Vertical units are grams per cubic metre. Dashed horizontal limits correspond to twice the single-report error.

## Continuous-exponent follow-up

The lead [registered a separate check](continuous-plan.md) after observing the grid transition. For exponent departure d between zero and 0.01, [interval checks](continuous.txt) give the following brackets. Ambiguity holds through the lower endpoint and separation holds from the upper endpoint. The interior remains unresolved.

| Design | n=1−d | n=1+d |
|---|---:|---:|
| Best over continuous speed choices | [0.0047819, 0.0047824] | [0.0048037, 0.0048042] |
| Registered quartet | [0.0048301, 0.0048306] | [0.0048511, 0.0048516] |

The continuous designs may differ by direction. At the lower endpoint a nuisance pair keeps the two curves within tolerance over all allowed targets. At the upper endpoint a signed contrast over four targets proves separation. The [review](review.md) discusses alternation, stationary points and extending the bounds between exponent values. The interval computation relies on experimental mpmath arithmetic. The direct rational grid checks do not require that numerical argument.

## Sensitivity and scope

At ε=0.01 the fixed quartet's first detections move to 0.984 and 1.017. At ε=0.05 it detects none of the scanned departures. An additional independent speed-dependent discrepancy of just 0.02x² per curve conceals both 1% alternatives even with the original error budget. The guarantee therefore depends strongly on a common confinement scale and on the chosen form of inertia.

On the study interval and primary box the density slope in normalized speed is bounded by 120×1.05×8^0.05+10<150. A conservative speed allowance using the entire ε=0.003 budget is |Δx|≤0.000020, or 0.06 μm/s at the stated speed scale, provided the perturbed speed remains in range. Density preparation, radius mismatch and other errors must share the same budget. Temperature variation, wall interactions and nonterminal motion could invalidate the assumptions.

The [independent contrast calculation](independent.txt) confirmed both quartet crossings. [Related optimal-design work](https://arxiv.org/abs/2208.13439) and [the search record](sources.md) limit claims of originality. This is a synthetic benchmark. An experimental note for *Measurement Science and Technology* would require a feasible density protocol and separate validation of the wall and inertia model.
