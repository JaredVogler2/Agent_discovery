# Identical axial curves and distinct geometric shear limits in a mixed-width ribbon model

Methods manuscript for critical review. [Primary protocol](protocol.md), [inverse follow-up](recovery-plan.md), [proofs](proof.md), [independent review](review.md), [source record](sources.md) and [replay](README.md).

## Abstract

Two periodic weaves can have identical warp and weft extension functions but different limits on angular travel. In a frictionless ribbon model a width-weighted switch count controls axial response, while the most restrictive active transition controls shear. An exhaustive search of balanced labeled 6×6 cells in nine width layouts finds a pair with matching axial response and geometric limits of 32.954° and 40.491°. Over 27 combinations of width scale, thickness and allowed slope, the difference remains above 6.75°. For a specified link spring law, known layout and dimensions, only width ratios 1.5 and 2 in the interval [1,2.5] permit exact equality with a different limit in this class. These are kinematic and computational results. We did not measure a physical locking angle.

## Background

Classical studies address [unit-cell geometry in shear](https://doi.org/10.1016/S0266-3538%2896%2900136-4), [three-dimensional fabric modeling](https://doi.org/10.1080/00405000701830326) and [architectures beyond plain weave](https://doi.org/10.1016/j.compstruct.2010.11.014). [Pradhan et al.](https://arxiv.org/abs/2606.23658) vary strip width and spacing and study picture-frame shear, while [Barbagallo et al.](https://arxiv.org/abs/1604.04298) illustrate bending and sliding in unbalanced bias extension. The inverse question here concerns how much two perfect tensile curves can reveal about a limit even under deliberately simplified contact assumptions. Width distributions, material, spacing and contact model are shared between the compared cells.

## Kinematics and loading

A ribbon occupies a strip in projection and has vertical thickness t, with center height z constant across its width, |z|≤t/2 and longitudinal slope bounded by S. Parallel projected axes are equally spaced before shear. At the crossing of two strips, a binary over/under instruction requires one center at +t/2 and the other at −t/2. Every ribbon crosses both above and below in each repeat. The imposed trellis changes the crossing angle from π/2 to π/2−γ while maintaining unit projected pitch along each yarn. No friction or axial tension limit enters the geometric feasibility definition.

Neighboring parallel ribbons of mean width q require cos γ≥q. Across that same pair, a traveling ribbon of width w changing sides additionally requires

$$
 (1-t/S)\cos γ\ge q+w\sin γ.
$$

Projection of each crossing onto the traveling ribbon forces a flat segment of length (b+w sin γ)/cos γ for crossed width b. Between opposite plateaus the remaining span must accommodate a height change t. The [constructive proof](proof.md) gives necessity and sufficiency. Uniform-width interlaced cells consequently share one geometric limit.

Axial loading follows a separate zero-shear path. Increase pitch along the tested family by e with fixed transverse pitch. The free bridge length is √((1−q+e)²+δ²), with δ=t on a switch and zero otherwise. For each family, group links by crossed widths narrow/narrow, mixed and broad/broad. In a class with N narrow and B broad switches and width ratio r, the weighted switch count is N+rB. Because each layout fixes the total by class, equal weighted counts imply equal axial energies and forces for any link law proportional to own width and otherwise dependent only on family, switch state, q and e.

## Search and controls

Of six warp and six weft ribbons, two in each family are broad, at indices 0,k and 0,l with k,l independently 1,2,3. Each row and column has three over and three under positions. We evaluated all 297,200 labeled balanced matrices per layout, keeping rotations and reflections. We grouped within layout by six integer weighted totals at r=2. The nominal narrow width is .25, thickness .04 and slope cap .5. Selection maximized the within-group angular difference with prespecified lexicographic tie resolution. This is an existence search. Counts do not estimate frequencies in textiles.

The [primary census](layouts.csv) found 544 of 61,037 groups with unequal limits. They contained 32,308 labeled cell-layout combinations out of 2,674,800. An [independent enumeration](independent.txt) matched every layout count and the chosen pair. Its layout has k=1,l=2 and weighted totals (6,16,0) and (11,7,4). The group contains 32 matrices.

![Two plan views and their geometric limits with varying width ratio](design.png)

**Figure 1.** Horizontal blue ribbons are warp. Ochre vertical ribbons are weft. Red markers indicate switches between the neighboring broad warp ribbons. A switches the two broad wefts there, B switches four narrow ones. Compensating changes occur at mixed gaps. At width ratio two these patterns give equal weighted totals. [Binary instructions](disclosure.md) specify both cells.

Cell A reaches the broad-on-broad transition limit at 32.954°. Cell B reaches a broad-on-mixed limit at 40.491°. We held the pair fixed in a factorial screen of narrow widths .23,.25,.27, thicknesses .03,.04,.05 and slope caps .4,.5,.6. The difference ranged from 6.759° to 8.484°, exceeding both the nominal 5° and stress 3° targets. In 120 tests, [linear feasibility](validate.py) using projected contact endpoints confirmed the predicted side of each limit at ±.0001°, including uniform width and two detunings.

For direct force checks we used energy w(L−L₀)²/(2L₀), L the bridge length and L₀ its initial value. All 101 sampled strains in [0,.1] agreed to 1e−10 in both families across the factorial. At r=1.9 and 2.1 the angular gaps were 6.813° and 8.253°. The maximum relative force discrepancies over nonzero sampled strains were .00206% and .00307% respectively, measured against the smaller force. Exact equality breaks in those cases.

## When do exact curves identify the limit?

In a [registered theoretical follow-up](recovery-plan.md), we proved that under the displayed spring law and known geometry except for the over/under bits, equality of the two full axial force curves implies equality of weighted switch counts for r>1. Distinct gap classes have linearly independent switched-minus-flat force functions, as shown by their separate complex singularities. With irrational r each integer pair N,B is then identifiable. Different activation of a contact class requires a rational collision r=−ΔN/ΔB. Only 24 narrow and 12 broad links per family are available. The resulting finite list in [1,2.5] contains 65 ratios including the uniform control.

The [extended census](rational.csv) and [rational angle check](certify.txt) found just one further exceptional ratio, 3/2. At that ratio two groups in layout 3,3 each contained different limits, with a maximum contrast of 3.759°. Uniform width provides no contrast. Thus ambiguity at two isolated ratios coexists with very small observable force changes under nearby perturbations. This conclusion depends on the absolute force calibration and specified dimensions and link law.

## Comparison with a published specimen

For context we measured vertical spans in [Barbagallo et al., figure 11](https://arxiv.org/abs/1604.04298), an unbalanced interlock at 56 mm clamp displacement. We viewed the photograph during scouting and fixed the extraction window and thresholds before computing ratios. The median central span divided by the pooled median near the ends was 101/166=.608 at the main threshold and .587–.633 across thresholds. The ideal symmetric trellis transverse ratio √(1−sin γ) at the two theoretical limits is .675 and .592, respectively. The photo has an asymmetric profile. Its apparent symmetric angle varies from 36.83° to 40.93° depending on threshold. These are inferred equivalents. Neither the motion assumption nor a locking event is established for the photograph. The apparent numerical proximity to cell B provides no validation.

## Limitations and proposed tests

Twist, local section rotation, compression, free changes in pitch, yarn sliding and buckling can all relax or preempt the calculated limit. A common slope cap is an input rather than a constitutive prediction. The extension assumption enforces a particular straight bridge and ignores secondary bending and contact energy. A physical comparison would need matched ribbons, local height measurements, both axial force curves and an independent definition of first obstruction versus buckling or stiffening. A methods submission to *Textile Research Journal* or *Mechanics of Materials* should follow additional literature review and testing. No manufacturing or patentability conclusion is supported by the simulations.
