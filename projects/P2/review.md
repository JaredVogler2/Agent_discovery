# Channel game review

The lead used the frozen spectra and protocol before seeing primary outcomes. Run `python3 -B game.py > game.csv` then `python3 -B match.py` after generating pairs.csv. The calculation uses the same SciPy HiGHS library with an independently formulated game and the interior point method.

For each integer shift segment, one player chooses a corner of the gain, offset and slope box and an endpoint of the segment. The other chooses a wavelength and a sign. Payoff is the signed residual with a zero payoff option. The convex hull of model spectra equals all legal fits in the segment. Mixing endpoint spectra uses the gain-weighted mean shift, with positive total gain. Conversely mix corners to produce the same coefficients at both endpoints, then interpolate. For independent shifts, use each band's upper prediction for the observed-minus-fitted side and lower prediction for the opposite side. Continuity ensures all intermediate values are attainable.

The LP maximizes the worst expected payoff of a distribution over signed channels. Normalizing both returned strategies yields opposing bounds by taking extrema against pure responses. Require a gap below 10⁻⁷ per game. The best segment gives the shared score. Across 432 primary scores the largest difference after rounding to nine decimals was below 5.1 × 10⁻¹⁰. Both calculations found zero added alternatives. This check cannot test source calibration or independence of specimens.

For the transfer run `python3 -B blend_game.py > blend_game.csv` and `python3 -B blend_match.py` after producing grid.csv. The six new contaminants at 41 mixture fractions each gave identical reversal indicators and maximum margin discrepancy below 5.1 × 10⁻¹⁰. This finite grid check does not independently bound lengths between grid points. All three nominally anhydrous controls reversed over some range and so did the neutral blend. Inferring hydration from this behavior would be unwarranted.

The lead also searched Crossref bibliographic metadata on 2026-12-28 UTC, six records per query.

- spectral matching mineral wavelength shift continuum misregistration uncertainty reflectance library
- mineral spectra alignment dynamic time warping calibration classification mixtures wavelength

The results include [optical correction of spectral shift](https://doi.org/10.1364/osac.2.002217) and unrelated alignment methods. This limited title screen cannot establish novelty for the mineral test.
