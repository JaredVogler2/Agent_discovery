# When does shifting a pixel grid stop separating two disks?

*Methods note • synthetic silhouettes and a geometric limit*

## Abstract

We model the chance that two separate opaque disks produce a single thresholded component. For a fixed gap of at least 1/√2 pixel, the large-radius limit depends on the projection of the chosen neighbor steps. Below the maximum projection, irrational slopes eventually give a merger at every grid shift. At a primitive integer direction k the limiting probability is min(1, |k| times the projection excess). We derive a transition law for angular changes of order 1/√R. Our registered prediction of accuracy within five percentage points at R=2,048 **failed**. At an offset of −1.2/√R radians from (4,3), the limit was one but finite-radius bounds gave 0.80454–0.80713. Projecting onto (7,5) explains why the limiting expression overestimates the merger rate. Finite checks concern idealized square detectors and specified blur, without measured images.

## Imaging question

Consider counting circular silhouettes in a backlit image by thresholding each pixel at half its fully occupied signal and counting connected components. If a second exposure shifts the sampling grid while preserving the objects, can this restore the true count? [Topology-preserving digitization](https://doi.org/10.1023/A:1008273227913), [blurred shape recovery](https://doi.org/10.1007/978-3-540-31965-8_35) and [grey-scale geometric estimation](https://doi.org/10.1007/s10851-013-0469-9) provide related foundations. We examine a particular failure regime in which particle radius grows while edge separation stays of pixel order. This could represent adjacent large objects with a thin intervening film. Increasing microscope magnification at fixed object geometry generally scales both gap and radius.

![Two synthetic mask phases and departure from limiting merger probability](figure.png)

**Figure 1.** A and B show illustrative square-pixel masks for disks of radius 4 with horizontal gap 0.90, without blur. The grid moves half a pixel along the line of centers. Orange circles mark true boundaries. C compares the registered limiting law with follow-up continuous-phase bounds at radius 2,048, gap 1.32, eight neighbors. Full bound widths are below 0.0034.

## Model and reduction

Place centers at ±(R+g/2)n with unit normal n and R≥2. Pixel centers are a translated integer lattice. The translation is uniform modulo that lattice. A pixel measures the area of its unit square occupied by the union. A secondary calculation convolves the square response with a uniform square of half-width 0.1. Write b for the support radius, √0.5 or √0.72 respectively. Assume g≥b. Each disk creates a nonempty mask connected even by axial steps. Indeed the response is nonincreasing in each absolute coordinate displacement. For each fixed other coordinate, averaging over a symmetric interval preserves this property, starting from disk indicators. Stepping toward the nearest lattice coordinates never lowers coverage, and ties along a nearest coordinate connect to each other.

The mask of the union equals the union of the individual masks in this regime. To see why, the disk interiors lie beyond opposite ends of a slab of width g. The response kernel projected on n is symmetric and unimodal, by convolution of centered uniform intervals. Write its support as [−a,a], a≤b. For both disks to contribute, the slab must have both endpoints inside that support. Since g≥a, it then covers at least half the kernel mass. Sliding a fixed interval of that length to either end minimizes its mass by unimodality. Finite disks fall strictly short of filling the two exterior half-planes whenever both contribute. Thus a mixed pixel cannot pass. If only one contributes the assertion follows directly.

For a single disk, any center at distance at most √(R²−b²) passes because the inward half of the response kernel fits in the disk. Every passing center lies strictly inside radius R, by comparison with a tangent half-plane and strict curvature. The inner guarantee also covers a nearest lattice center. Consequently a merger requires a neighbor step v from the negative to positive disk with n·v>g. Four neighbors allow axial unit steps. Eight also allow all diagonal unit-coordinate steps. Set h(n)=max n·v. At g≥h(n) a merger is impossible, including equality.

Let z denote a candidate edge midpoint, on the shifted lattice plus v/2. Define a=(R+g/2)n−v/2. A necessary lens and a sufficient lens are

    |z+a|² ≤ R²−d    and    |z−a|² ≤ R²−d,

using d=0 and b² respectively. This follows by subtracting each disk center from its edge endpoint. Equivalently |z|²+2|z·a|≤R²−|a|²−d. A hit gives the corresponding point-sampled edge. Translation of this lens against a fixed lattice connects to [lattice avoidance](https://doi.org/10.1002/rsa.20138). Here we condition on orientation.

## Limiting merger law

At fixed irrational slope and w=h(n)−g>0, select a maximizing step. The projection of integer lattice points onto n is dense because the coordinate ratio is irrational. For every translation one can place a midpoint with |n·z|<w/4. The strict inequality holds on an open neighborhood of that translation. Compactness of the phase square gives a finite set of candidate edges covering all translations, hence bounded |z|. Dividing the lens inequality by R now gives a sufficient hit uniformly for large R.

For primitive integer k let K=|k|, n₀=k/K and t₀ its positive perpendicular. Rotate n₀ by τ/√R radians to obtain n. Put w=h(n₀)−g>0. For fixed τ the limit of the uniform merger probability is

    min(1, K(w+τ²))       for |τ|≤√w,
    min(1, 2K|τ|√w)       for |τ|≥√w.

**Proof.** Use a maximizing step at n₀. For a possible hit the lens requires |z|=O(√R) and z·n=O(1), hence x=z·n₀ is bounded. Set y=z·t₀/√R. Expanding the squared-distance inequality divided by R gives

    y² + 2|x+τy| ≤ w + O(1/√R)

uniformly on bounded (x,y), with either choice of d. The limiting region has interior about zero. Its projection onto x is [−B,B] where B is the maximum of |τ|s+(w−s²)/2 for 0≤s≤√w. This gives half the unclipped widths above.

The x rows of midpoints are spaced 1/K by primitivity, with phase uniform modulo that spacing. On each row the y spacing K/√R vanishes. A row strictly inside the projected interval meets an open interior slice and eventually gives a sufficient hit. Outside the closed projection no bounded sequence of hits is possible. Tangencies have phase measure zero. All maximizing steps have the same projected midpoint shift since k·v is the same integer. If w<1/K, any strictly lower step projection is at least 1/K below the maximum and cannot contribute for large R. If w≥1/K, the maximizing step alone already gives limiting probability one. Integrating the phase indicator proves the formula. At fixed rational slope use τ=0. At w=0 and fixed orientation the strict outer bound rules out a hit.

This result permits bounded symmetric square blur under the stated gap condition because both radial bounds give the same limit. It does not give a uniform finite-radius approximation over directions.

## Registered numerical challenge

The [plan](protocol.md) fixed (1,0), four neighbors, g=0.90, then (1,1) and (4,3), eight neighbors, g=1.20 and 1.32 respectively. For 13 offsets per case we tested 256 by 8 phase midpoints, along the reference normal spanning 1/K and tangent spanning K. This rectangle is a fundamental domain since successive normal rows differ by one integer translation and their tangential period is K. We tested inner and outer lenses by searching integer rows. For fixed ordinate the lens score is a convex quadratic plus an absolute value in the abscissa. Its lattice minimum is attained next to the continuous minimizer. [Grid results](window.csv) use floating point arithmetic. The nearest computed margin to a decision cutoff was above 0.000011.

|Radius|Worst endpoint error from formula|Worst error freezing τ at zero|
|---:|---:|---:|
|8|1.000|0.400|
|32|1.000|0.400|
|128|0.960|0.680|
|512|0.760|0.748|
|2,048|0.196|0.900|
|2,048, doubled resolution|0.196|0.900|

At the target radius the worst error was less than half that of the frozen-orientation baseline but above the required 0.05. At smaller radii rotation can even remove all admissible step directions. For the separate irrational (1,√2) control at gap 1.20, lower and upper merger counts out of 2,048 were 358–644 at R=8, 1,160–1,300 at 32, 2,000–2,028 at 128 and 2,048–2,048 at both larger radii. These sampled counts alone cannot prove a statement about every translation.

The [direct check](direct.csv) used signed quadrant areas computed by integrating circular arcs over each pixel, then labeled the full masks. Across 28 settings and 256 shifts each, no outcome violated the two bounds or mixed-pixel prediction, and no area was within 10⁻¹⁰ of half. At radius 4 the merger counts in the order axis, diagonal, oblique and irrational were 16, 42, 6 and 46 versus point-sampling counts 24, 62, 14 and 50. A [second implementation](review.md) agreed on the totals. Its investigator had received the top-line findings before reporting that check. Both programs used the same quadrant identity and SciPy labeling. This confirms consistency, with potential for shared errors.

## A competing direction at finite radius

The [follow-up](finite-plan.md) used the same settings after seeing the primary discrepancy. For each relevant case only one oriented step can contribute, or none. For each candidate primitive integer vector k of length K≤32 we measured the full outer lens width along that direction in units of row spacing. With A=|a| and p=|a·k| this is

    2(RK−p)                         if Rp≥KA²,
    2√(R²−A²) |det(a,k)| / A       otherwise.

For a nonempty lens the extreme is the supporting point on one circular arc if it lies in the other disk, otherwise a circle intersection. These two alternatives give the displayed values. Width clipped at one bounds merger probability from above since a row must meet the projection. Conversely an inner-lens chord at least K long ensures a hit whatever the tangential phase. Chord length is even and concave across the projection by central symmetry and convexity, so bisection finds the centered band giving this guarantee.

Use the narrowest of the tested directions. For the worst case, (4,3) at τ=−1.2 and R=2,048, reference width was 3.27546. Direction (7,5) instead gave 0.832785. Thus over 16% of translations must separate, even before considering where the points fall along a row. The full-period criterion guaranteed a merger fraction of at least 0.75297. The finite angular discrepancy can be large even though the small parameter 1/√R is only 0.0221.

To refine, condition on normal phase s in [0,1). Row j has normal coordinate (j+s)/K and tangential points spaced K, shifted by j times the transverse projection of any integer solution u of k·u=1. Subtract this shift from each lens chord, take their union modulo K, and divide covered length by K. Integrating over s gives the exact hit probability. The code partitions s into 4,096 bins. For each defining disk, using the greatest and least normal distance to its center within a bin gives nested lower and upper chord intervals. Intersect the two disk bounds row by row, then take the circular unions. Averaging their lengths encloses each integral in exact arithmetic. The implementation uses ordinary floating point without directed rounding.

For the worst original offset the [continuous calculation](finite.csv) gives bounds 0.80454–0.80713, or 0.80361–0.80713 under added blur. An independent [quadrature check](lens_check.py) of the inner, outer and broadened inner lenses gave approximately 0.804782, 0.806882 and 0.803858. Over all 40 cases at R=2,048 the largest unblurred range was under 0.00337, versus the 0.02 diagnostic criterion. Under extra blur it was under 0.00450. The doubled grid differed from corresponding integral enclosures by less than 0.00147. For the oblique series at radii 32 and 128 the largest unblurred ranges widened to 0.0520 and 0.0287. These are deterministic enclosures conditional on the model, without sampling confidence claims.

## Use and limits

If the merger probability per exposure is p, m independent uniform translations all fail to separate with probability pᵐ under this model. Repeating the same phase does not give that reduction. Components derived from a fixed threshold can remain merged despite many shifts. A deliberate change of orientation may help, but even a large particle can lie near another integer direction. At practical radii calculate finite bounds or simulate the detector directly before choosing shifts.

The simplified detector omits shot noise, gray-level drift, unequal object sizes, nonuniform illumination, diffraction tails, motion during exposure and interactions with additional particles. Fixed physical gap and anisotropic pixels require a different scaling analysis. The result says nothing about whether fitted silhouettes, learned instance segmentation or expert inspection could resolve the same pair. Controlled target images with measured point spread and stage translations would provide a physical test.

[Sources](sources.md) · [Reproduction](README.md). AI-generated methods draft for review. Potential venue after specialist prior-art checks is *Journal of Mathematical Imaging and Vision*.
