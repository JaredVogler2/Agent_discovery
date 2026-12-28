# W3 • Common-port extension

28 December 2026. The original numerical comparisons at fixed midpoint are complete. The following is an additional prediction from algebra before testing any nonzero offset. Moving from d to λ/2−d about a common midpoint needs four different ports except at d=λ/4. Can three ports sharing the first microphone achieve the same precision?

Retain the [protocol](protocol.md) pressure model and swaps. Displace the second midpoint by known signed h, so q=k h. The two midpoints lie symmetrically about the new origin and use local reflections r exp(iq) and r exp(−iq) respectively. Effective distance to the termination is still unknown. For |q|≤π/2−θ predict the exact minimum separation for gap g is

    asin(sin θ (1−t)/sqrt((2+2b)(1+t²+2bt))),
    b=cos θ sin |q|,     t=sqrt(1−g).

A common first port gives q=π/2−θ and b=cos² θ. Expect a strictly smaller separation than the centered layout but greater than a repeated single spacing at every positive gap and 0<θ<π/2. A worst pair should lie on the imaginary axis at the new origin, with phase chosen to maximize both norms. The delay is still common across all four runs.

For each original θ and g use q=(π/2−θ) times −1, −1/2, 0, 1/2, 1. Run the same angular grid and 20,000 exact-gap random pairs per case, in θ, g, factor order, default_rng(31094), separately from the original tests. Verify the candidate pair and absence of violations to 1e−9 radians. At a shared port also evaluate pressures directly at positions 0, d and λ/2−d to verify the coordinate conversion. Invert at the same four error levels. Fail the corresponding conjecture on any violation. No assertion of exactness for different offsets between candidate worlds, or unknown gain. These tests use modeled pressures only.
