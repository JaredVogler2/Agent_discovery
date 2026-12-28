# AD2 • How many readings identify a striped aperture?

28 December 2026. Mathematical and synthetic optical investigation. Literature screen and exploratory symbolic reduction before testing. No measured room data.

## Model

A vertical rectangle of width W, sill at height zero and top H, emits uniform diffuse luminance through open bands, zero through closed bands. A layout opens at most m horizontal intervals spanning the width. Equality is up to null sets. All observers and meters are on the centerline at distance d>0 from the wall. No reflections, sun, other light, frame or scattering. Workplane meters face up at height −a with a≥0. Relative to source luminance the horizontal reading per unit height z in the aperture is

    d (z+a) F(d²+(z+a)²),    F(t)= integral over |x|≤W/2 of (t+x²)^(−2) dx.

An eye faces the aperture, height e. Its vertical illuminance kernel is d² F(d²+(z−e)²), and bright solid angle has kernel d times the width integral of (d²+(z−e)²+x²)^(−3/2). The ranking of any strictly increasing vertical-illuminance-only glare surrogate is that of the vertical reading. No human ratings or full glare probabilities are inferred.

## Mathematical predictions

Any 2m distinct horizontal meter distances on one plane identify the layout. With fewer, even complementary layouts can match. Try strict total positivity via the Laplace representation in y=(z+a)², sign changes and Hobby–Rice bisection. For 2m or more fixed distinct distances let δ be the length of the symmetric difference and Δ the maximum absolute meter difference. Predict a uniform bound Δ≥c δ^p, with optimal (smallest) exponent p=4m at a=0 and p=2m at a fixed positive. Constants may depend on the panel and geometry. For both planes together (each with at least 2m distinct meters) predict optimal p=2m. Prove bounds and seek matching constructions. A proof gap or counterexample defeats the corresponding assertion.

## Numerical challenge

For m=2 take complementary layouts with three ordered cuts, A open first, and three exact equal horizontal readings at distances s,2s,4s on a=0. Use design.csv for all dimensions (m). Find cuts for every s in the file, seek uniqueness or state a selection rule (smallest lexicographic root if necessary), verify meter residuals below 10⁻¹⁰ of full aperture. Primary prediction is that for one or more prescribed s, at eye distance .50 moving from e=.30 to .65 reverses the sign of the A−B difference for both vertical illuminance and bright solid angle, with the same direction and magnitude at least .03 of the respective full-aperture value at each endpoint. Otherwise fail. Report all cases. Include q=3s as fourth workstation, same three on plane a=.30, and comparisons after rounding cuts independently to nearest mm. Test eye distances .35, .75, 1.00 as sensitivity only. Require independent agreement within 10⁻⁷ on cuts and primary normalized optical contrasts.

Check predicted exponents for m=1,2,3 with layouts supported on [0,h], h=.2,.1,.05,.025,.0125 m. Within that span alternate signs in normalized y, with 2m−1 cuts sin²(jπ/(4m)), j=1,…,2m−1. Outside both are dark. For the combined panel also use these cuts directly in normalized z. Report log₂ ratios of successive Δ for six meter distances and compare final values to the predicted exponents. Treat deviations above .25 as convergence warnings distinct from analytical failures. These are deterministic tests with no statistical or operating claim.
