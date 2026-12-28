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
