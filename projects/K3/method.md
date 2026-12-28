# What a projected lag decision can certify

Let H map station offsets to ordered pair differences on the complete six-station graph. Set R to the two-column matrix of longitudes and latitudes. Raw decoding uses P=I and Plane decoding projects orthogonally away from the columns of H R. In either case let z_c=P H c for c in the 25-element candidate set. For a measured 15-vector y select the nearest z_c to P y.

## Exact separation in lag space

For Plane, replacing y by y+H R v for any v leaves every score unchanged. For any six-vector u,

    ‖H u‖² = Σ_(i<j) (u_j−u_i)² = 6 ‖u−mean(u)‖².

Thus squared projected distances between candidates equal six times the least squared residual from regressing their difference on a constant and longitude and latitude. For Raw retain only the constant. [Exact enumeration](geometry.py) uses rational coordinates and the two-by-two Gram inverse on centered coordinates, checking all 300 pairs.

Write ρ for half the smallest candidate distance. If the lag model is y=Hc+H R v+e, Plane recovers c whenever ‖P e‖<ρ. This follows by triangle inequality. The bound is sharp in the continuous lag model since a closest pair's midpoint admits either explanation with norm ρ. Raw has the same guarantee for v=0. The midpoint argument need not give a tie on the discrete lattice of picked integer lags.

A qualified call means P y lies inside exactly one open ball of radius ρ. Its truth still requires the error model. If all candidate residuals exceed ρ, the rule withholds qualification. Variability around cycles can inflate residuals for every candidate equally. This conservative rule was fixed before testing. Rounding near ties is a numerical convention, not part of the ideal theorem.

## What a direction change preserves

For a centered matrix D with three independent columns, let Q be an orthonormal basis for those columns. The S score between series D and E is

    ‖Q_Dᵀ Q_E‖²_F/3 = trace(Q_D Q_Dᵀ Q_E Q_Eᵀ)/3.

It is the mean of three squared canonical correlations. Right multiplication by any constant invertible matrix leaves the column space unchanged. This covers the synthetic FRN mixing and allows distinct static calibrations at different sites. It does not include dynamic induction, filtering in one component or nonuniform sampling. If a delayed input signal is identical to a timestamp-shifted input in all components, no downstream scoring rule can distinguish those causes. More generally a model admitting an arbitrary station-specific common transfer delay makes the clock shift unidentifiable.

In the injected gradient tests the waveforms are interpolated first, then lag estimates are recomputed. Projection invariance holds for exact additions in the space of pair lags. Discrete maximization, noise and different local signals mean the estimated changes need not equal the imposed gradient. No theorem promises improved classification on these waveforms.

## Follow-up with arbitrary pair corruption

Allow an adversary to replace k entries of the lag vector arbitrarily, with k=1 or 2, while the Euclidean norm of errors at all remaining entries is bounded by ε. For Plane let G=H R, or use zero columns for Raw. Define

    Δ_k = min over distinct c,c' and |D|=2k of
          min_v ‖[H(c−c')−G v] outside D‖₂.

The nuisance gradient must be refitted after erasure. A decoder computes the smallest residual norm for each label after removing k entries and fitting its own nuisance gradient on the rest. Two labels with residuals below Δ_k/2 are impossible. Delete the union of their exceptional sets, enlarge this union to 2k if necessary, then subtract the two fits and use the triangle inequality. Conversely at a minimizing pair and deletion set, assign the midpoint of the two fitted signals on retained entries, using a minimizing gradient difference. Split the erased entries into two sets of k. On each set take the prediction of one label and let the other treat this set as corrupted. This exhibits ambiguity at ε=Δ_k/2 and proves sharpness in the continuous error model.

For the Hamming distance, no three station coordinates are collinear. Any nonzero gradient produces equal scalar delays on at most two of the stations unaffected by c−c', since these stations would otherwise lie along a common level line. At most two station values are modified by c−c', so even after modification an equal-value group has size at most four. The maximal number of agreeing pairs among six stations under this restriction is 7, from a 4+2 partition. Thus at least 8 of 15 pairs differ. When the gradient vanishes the station vector c−c' is nonconstant. The most unequal partition is 5+1, yielding five differing edges, attained by a null and a one-station change. This gives exact minimum Hamming distance five regardless of the allowed gradient. It guarantees correction of two arbitrary pair replacements when the other lag measurements are exact.

[Exact radii](robust.txt) use integer coordinates in millidegrees and a Gram inverse in rational arithmetic. Squared projected distances use Python integers after summing the unscaled integer products in 64-bit arithmetic. All surviving station differences span the two-coordinate plane after each allowed erasure. Numeric decisions use pseudoinverse projections and rounded squared distances as in the primary analysis. In particular an adversarial guarantee on lag vectors cannot address causal ambiguity about the waveforms.
