# AB2 • An extra color or a reference observation?

28 December 2026. Prior-art and material-scale screening, preliminary symbolic reduction and order-of-magnitude hand calculations only. The following is a synthetic stress-optic inversion benchmark. It does not estimate any specific glass product or prescribe physical loads.

## Model

Assume a homogeneous 30 mm optical path, uniform principal stress difference s∈[0,80] MPa with known axes, and phase-stepped signed retardance in cycles modulo one with circular error ≤ε per observation. The model signal is

    F(s,λ,a,b) = 90 s (a+b xλ) / λ,      xλ=(589.3/λ)²−1.

Wavelengths are exact in nm. The nominal stress-optic coefficient is 3 nm/(mm MPa), multiplied by a+b xλ. Independent bounds |a−1|≤.03 and |b|≤.025 describe a scale and a first inverse-square wavelength term. SCHOTT TIE-27 motivates a scale and anchor, not these dispersion or error assumptions. Use close wavelengths 575,589.3,605 and spread wavelengths 450,589.3,650. A design's ambiguity is the **largest** stress separation between two admissible worlds that can yield identical readings under the error budgets. The coefficients may differ across worlds but are shared by a specimen and its reference within each world. Stress differences are nonnegative and no raw intensity sign ambiguity is modeled.

## Designs and predictions

At primary ε=.0025 cycles compare the base triad, one additional phase of the unknown stress at λ=405,410,…,700 excluding wavelengths already in use, and one additional reading at known reference stress R at 589.3 nm with R=10,20,…,80 MPa. Choose the smallest ambiguity in each family, retaining ties. These have equal count of scalar readings. Hardware and calibration burdens may differ.

Predict a reversal. With close colors the best fourth color beats the best reference by at least 1 MPa and with spread colors the best reference beats the best fourth color by at least 1 MPa. Failure of either prediction fails the primary comparison. Also predict a positive ambiguity floor for arbitrarily many additional unknown-load wavelengths when scale remains uncertain. At fixed base triads compare exact known coefficients (a=1,b=0), scale-only uncertainty and slope-only uncertainty. Repeat the full search at ε=.001, .005 and .010 cycles as sensitivity without changing the primary decision. No instrument-performance or population interpretation.

## Exact tests

Let S=80 and D=s₂−s₁≥0. Predict that for a reference satisfying 2×.03×90 R/589.3 < 1−2ε it suffices to examine pairs s₂=S, s₁=S−D. For u=s₂a₂−s₁a₁ and v=s₂b₂−s₁b₁, predict the exact rectangle

    (1−ρ)D − (S−D)r ≤ u ≤ (1+ρ)D + (S−D)r,
    |v| ≤ (2S−D)β,

where ρ,β are scale and slope half-widths, r=min(2ρ,2ε·589.3/(90 R)) or 2ρ without reference. Prove sufficiency and necessity. Enumerate compatible integer fringe differences satisfying |90(u+v xλ)/λ−kλ|≤2ε. Use exact rational polytope projection and verify attaining original-variable pairs across all designs. Cross-check the primary grid with an independent implementation. Compare largest ambiguity with the zero fringe-difference branch and flag any disagreement over 1e−6 MPa. Report all materials, thresholds and sensitivity cases and repeat the search for prior work.
