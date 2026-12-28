# Touching arcs and the effect of rounding on whole-sector coverage

Methods draft, 28 December 2026. Possible venue *Applied Mathematical Modelling*. Authorship and external review pending. Descriptive historical geometry only, outside flight operations.

## Abstract

There are two ways to cover an uncertain sector with angular intervals. One interval can contain the sector, or different intervals can cover different parts. Their difference in angular measure is discontinuous when two intervals just touch. We give its exact gap formula, show that small independent angular errors lead to a jump distribution governed by permutation ascents, and derive the change on deleting one axis under shared errors. In a historical coarsening experiment using synthetic sectors and anonymous 2021 layouts, a uniform rounding model reduced squared error on 185 contact deletions from 675.31 to 279.42 square degrees. An infinitesimal jitter correction did slightly better at 267.97. A follow-up expectation failed. Shared perturbations tightened the bounds over an independent-gap relaxation for only two of these cases. No wind observations or actual deletion events enter.

## 1. A difference between two questions

Wind rose analyses estimate the frequency of conditions satisfying a cross-axis limit. [Chang](https://doi.org/10.1002/atr.1247) treats multiple orientations analytically. [Singh & Chopra](https://arxiv.org/abs/2011.11354) discuss orientation analysis using wind roses, and a [grouped-observation study](https://doi.org/10.5281/zenodo.25320331) compares assumptions within speed and direction classes. Here the randomization concerns rounding of the geometry. We ask whether an entire sector is covered, which differs from integrating the fraction of individual directions covered. Our angular measures are distinct from the time percentages described in [FAA Appendix B](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC-150-5300-13B-Airport-Design-Chg1-w-errata.pdf).

On the axial circle of circumference 180°, let each unoriented axis cover a closed arc of radius a, with 0<u<a<90°. An example is a fixed-magnitude vector for which the absolute orthogonal component cannot exceed its magnitude times sin(a). For each center θ consider the closed sector of radius u. Define two sets of centers and denote their angular lengths by

* A when every point of the sector belongs to at least one arc, with the arc allowed to depend on the point,
* P when a single arc contains the whole sector.

The first construction erodes the union by the sector. The second unions the separately eroded arcs. Write G=A−P≥0. Deletion can only reduce or preserve each of A and P, but the difference can move either way. We study ΔG=G_after−G_before for one deletion.

## 2. A gap formula and a discontinuity

Let g run over the cyclic spacings of consecutive axes, including the wrap. A singleton has gap 180°. Repeated axes have no effect. Define t=2a and l=2(a−u). Then

    φ(g) = g−l   if l<g≤t,   and 0 otherwise.
    G = Σ φ(g).
    ΔG = φ(g+h) − φ(g) − φ(h)

where g,h are the spacings incident to the deleted mark, with at least one surviving mark.

**Proof.** P is 180° minus the sum of positive parts (g−l)₊. In the original union, an uncovered interval occurs only when g>t. Such a hole rules out sector centers in an interval of length g−t+2u=g−l. Adjacent holes are separated by at least one full arc of length 2a, so these enlarged holes do not overlap. When there are no holes A=180°. Subtraction gives the stated sum in either case. Removal replaces g,h by g+h.

The strict inequality g>t is essential. At g=t the arcs share an endpoint that fills the seam. The gap contributes 2u to G. An arbitrarily small increase loses that entire contribution. The effect is on an interval of centers of positive measure. It persists even if the set of exactly aligned wind vectors has measure zero.

For a=30°, u=15°, delete an axis between gaps 10° and 50°. The merged gap contributes 30° and the original pair contributes 20°, giving ΔG=10°. Three axes with gaps 10°,50°,120° suffice. As shown below, arbitrarily small independent continuous jitter changes the limiting mean to −5°. This is a reversal of the difference between coverage rules. Neither rule gains coverage on deletion.

## 3. Dependent jumps

Let the marks have distinct nominal locations and add η times independent, identically distributed continuous errors Zᵢ. Couple the errors across η and retain the same values for surviving axes. Almost surely the order eventually remains fixed as η decreases to zero. The gap i→i+1 changes by η(Zᵢ₊₁−Zᵢ). It follows that

    lim (G_nominal − G_perturbed)/(2u) = Σ_{gᵢ=t} 1[Zᵢ₊₁>Zᵢ].

Thus the limiting mean replaces every contact contribution 2u by u, independently of the shape of the common continuous distribution. Boundedness of G justifies passing to expectations. Contact openings generally depend on each other.

**Full geometry.** If some gap is noncritical, each maximal run of k critical gaps uses k+1 distinct errors, with disjoint vertex sets across runs. Each relative ordering is uniform. Its ascent count has generating polynomial Eₖ₊₁(z)/(k+1)!, where Eₘ counts permutations of m objects by number of ascents. Multiply over runs. If every gap is critical, rotate the cyclic order to start at the least error. The first comparison ascends and the last descends. The remaining n−1 errors have uniform linear order, giving z Eₙ₋₁(z)/(n−1)!. These permutation laws are classical ([Petersen](https://arxiv.org/abs/math/0405479), [Özdemir](https://arxiv.org/abs/1901.01719)). The geometric statement identifies the edges whose comparisons enter.

**One deletion.** For the analogous limit based on ΔG, unaffected comparisons cancel. A new critical gap g+h=t contributes a positive Bernoulli(1/2) count. Neither old gap can then be critical. One old critical gap contributes a negative Bernoulli count. Two old critical gaps contribute the negative number of ascents among three consecutive errors, giving probabilities 1/6, 4/6, 1/6 at 0,−1,−2. The exceptional two-axis full cycle has exactly one ascent and contributes −1. Without contact the limit is zero. Using unrelated perturbations after deletion would introduce spurious jumps on unaffected arcs.

**Finite-width bins.** The difference between two independent uniform errors of bin width w has density (w−|x|)₊/w². For distinct marks on a grid spaced by w, order is preserved almost surely. Average each φ(g+x) against this density and apply the same additive formulas, including to the merged gap when n≥3. In our tests w=10°, a is 20°,30° or 40° and u=a/2. All breakpoints lie on the grid. Integration replaces φ(a)=0 by w/6 and φ(2a)=a by a/2−w/6. All other grid values are unchanged because the function is affine on the open integration interval. The merged-gap error uses the two surviving endpoints. The two incident gap errors are dependent through the deleted mark.

## 4. Tests

The [primary plan](protocol.md) preceded numerical tests. Direct closed-arc union and erosion checked the gap identity for 12,485 layout and threshold combinations on a 15° grid of two to six marks, including 5,384 full-coverage cases. Tests included 61,380 deletions, duplicate marks and u=0. On representatives modulo cyclic rotation we evaluated the gap score for all 333,390 error rank permutations counted across shapes and thresholds, and 1,948,470 paired deletion comparisons. Rank offsets in steps of 0.00001° made smooth changes smaller than the rounding tolerance of half a jump. No discrepancy occurred.

For an application independent of any real weather, we took anonymous patterns from the [OurAirports snapshot](sources.md) of 31 December 2021. Of 43,161 sites classed small, medium or large, 22,738 had at least one record flagged open of length ≥2000 ft. We excluded 22,190 with fewer than three such records, 101 with incomplete or inconsistent headings (including a deviation from reciprocity over 1°) and 243 with duplicate rounded axes. We retained 204 patterns as site records. Low-end true headings modulo 180° were rounded to the nearest 10°, ties upward. No runway designator was used. Original reports provide a finer comparison with potentially substantial rounding of their own.

We measured error in ΔG at a=30°, u=15°, weighting each deletion equally. A coarse contact is any of g,h,g+h equal to 60°. The primary prediction required at least 20 contacts and ≥20% MSE reduction relative to coarse geometry by the finite uniform model. The [independent check](review.md) used the same anonymized inputs and separate piecewise Gaussian quadrature before receiving the scores.

![Gap contribution and error by coarsening method](figure.png)

**Figure 1.** Left, closed contact and the infinitesimal mean. Right, mean squared error for all deletions, contact deletions and the subset of contacts without a finer contact. The minimax midpoint was studied in a follow-up.

## 5. Historical comparison

The 185 contact deletions across 81 sites passed the primary test. Average squared error fell by 58.62%. The correction reduced absolute error too. Both rounded and uniform models disagreed with the finer sign in 36 cases counting zero, including only one strict sign reversal. Better numerical fit did not improve sign agreement here.

|Subset|Deletions|Rounded MSE|Uniform MSE|Infinitesimal MSE|
|---|---:|---:|---:|---:|
|Contacts|185|675.31|279.42|267.97|
|All|627|209.30|92.16|89.11|
|Contacts excluding finer ties|151|790.94|206.80|218.02|
|Contacts weighted by site|185|589.19|263.82|251.77|
|Contacts weighted by gap pattern|185|309.88|221.95|199.05|
|Grid shifted by 5°|195|545.82|265.93|250.56|
|a=20°, u=10° contacts|252|338.62|77.00|94.93|
|a=40°, u=20° contacts|91|1021.87|413.56|440.06|

MSE units are square degrees. On the primary contacts mean absolute error fell from 19.52° to 14.16°. Strictly breaking every coarse contact and always predicting zero gave MSEs of 814.15 and 959.64. Using the opposite end for the finer reference gave the same primary MSEs. In 34 contact deletions the reference itself had an exact contact. There were only 13 distinct rounded patterns up to rotation and reflection in the contact set, with 69 cases from equally spaced triples. Equal pattern weighting reduced the uniform improvement to 28.37%. The infinitesimal mean outperformed the finite correction in the main test. The data support sensitivity to contact treatment without establishing the independent uniform model as the error law.

## 6. A distribution-free follow-up

The [follow-up](bounds-plan.md) was registered after seeing the primary results. For a deleted axis with two distinct neighbors let x,y be the changes to its two incident gaps due to three offsets in [−5°,5°). Exactly the following pairs are feasible

    max(|x|, |y|, |x+y|) < 10°.

The three offsets are a common translation of 0,x,x+y. They fit in the half-open bin precisely when their span is smaller than its width. No other mark can cross the neighbors. The open hexagon splits into six triangles at x=0, y=0 and x+y=0. On each open triangle, each interior radial edge and the center, the deletion expression is affine since the breakpoints and nominal values lie on the same 10° lattice. Take limiting vertex values separately on each piece for sharp infimum and supremum. The midpoint minimizes worst absolute loss even when some limits are unattained. As a relaxation, let the errors of both gaps and their sum vary independently in (−10°,10°).

An independent branch enumeration inside the investigator's code intersected the three affine domains subject to exact addition and optimized over their limiting vertices. Both methods agreed on all 408 registered parameter triples. All 2,531 finer-reference deletions including sensitivity scenarios lay inside the bounds.

**The tightening prediction failed.** Only two of 185 primary contacts tightened compared with the independent relaxation, far below 20%. On the tested grid with a contact this happened only for g=h=a. In that case the old gaps can independently approach an excess of 10° each, but their joint positive excess is at most 10° under the shared limit. The lower endpoint of the contrast rises from −20° to −10°. Eight of 185 primary contrasts admitted both strictly positive and strictly negative outcomes.

The midpoint reduced worst absolute error compared with the finite mean on 183 of 185 contacts, meeting the second 20% prediction. Mean worst errors were 43.89°, 26.23° and 23.68° for nominal, uniform and midpoint estimates. Midpoint empirical MSE was 263.02 on these same cases. For the a=20° sensitivity, the midpoint gave 95.79 versus 77.00 for the uniform mean. A worst-case guarantee does not order empirical MSE.

## 7. Scope

These findings describe selected geometric patterns and synthetic angular sectors. They concern neither actual winds nor operational availability. The inventory has no accuracy guarantee. Requiring complete headings and dropping duplicate rounded axes selectively removes parallel and near-parallel layouts. Deletions within a site are dependent, repeated patterns are common and sensitivity grids reuse records. No sampling intervals, population inference or historical closure claims are intended. The theoretical contact law assumes identical independent continuous perturbations. Shared rotation errors, discrete reporting, correlations and nonuniform center weights can change the observed effect. Separate data on rounding procedures and an independent geometry collection could test which model transfers.

[Search trail and references](sources.md) · [Reproduction](README.md) · [Second calculation](review.md)
