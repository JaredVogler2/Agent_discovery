# Direct coverage and lens integration

The lead saw the headline failure and the investigator's report of no direct-mask exceptions before implementing this check. Run `python3 -B area_check.py > area_check.txt`. Decompose the integral over a pixel into signed quadrant primitives evaluated at its four corners. The primitive integrates the lesser of the quadrant rectangle height and the upper circle arc, with a breakpoint where these cross. SciPy connected-component labeling then acts directly on the summed threshold mask.

The [counts](area_check.txt) give direction, connectivity, gap, radius, merged phases, center-sample merged phases and near-threshold pixel count. All 28 rows agree with the [direct calculation](direct.csv), covering 7,168 phases. No near ties or discrepancies between thresholding the sum and unioning the masks occurred in these cases.

## Single-row calculation

After receiving the proposed (7,5) direction, I checked the R=2048, τ=−1.2 example by numerical quadrature. Only step (1,1) can bridge the gap. Subtract that step from the center separation and center the resulting two-disk lens at zero. Its full width along (7,5) is less than the spacing between projected rows. Thus only one row can intersect the lens for each normal phase. Let K=√74 be the tangential period. Given the normal coordinate, a chord of length l has conditional hit probability min(l/K,1). The density of the normal phase is K. Consequently integrate min(l,K) over the normal coordinate.

Run `python3 -B lens_check.py`. This yields outer probability 0.80688234, inner 0.80478216 and broader-blur inner 0.80385808. All lie in the respective [reported ranges](finite.csv). Quadrature errors are estimates, with no guarantee on floating-point roundoff. These probabilities concern the bounding lenses under continuous uniform phase.
