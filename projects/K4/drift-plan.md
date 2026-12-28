# K4 extension • How much coherence is enough?

28 December 2026. Primary projection outcomes known. Separate diagnostic to determine if host attribution from moments is robust to bounded coherence error and finite-amplitude effects. Same masks and directions. No real target signal.

Each hypothesis allows a distinct nominal nonzero complex amplitude and, in each quarter, a deviation of modulus ≤ε times its own nominal modulus. Hold the two mean fluxes and the static detector response fixed. With a unit normal to the two jitter columns let r_q be the projected plus response divided by the projected minus response in quarter q. For positive ratios conjecture the smallest ε giving any exact overlap of host predictions under unrestricted harmonic shifts is

    (√max r_q − √min r_q)/(√max r_q + √min r_q).

Prove for complex amplitudes and construct matched real waveforms in the linear model. Normalize nominal plus amplitude to 0.001 of combined flux. Use nominal minus amplitude times 1/(0.001) equal to c=√(max r_q min r_q). Set relative plus injection to 2c/(c+r_q) and match minus injection by multiplying by r_q. Split the necessary differential pointing motion equally and oppositely between the two possible explanations. Report any nonpositive ratios or rank failures as failures, not omissions.

Predict that for unsmoothed empirical PRFs at d=0.25, for each pair of mask set and flux fraction, at least 90% of the 72 directions admit this exact linear-model witness with ε≤1% and each detector shift vector amplitude ≤0.0003 pixel. These are illustrative stress levels, not claims about instrument performance. Report sensitivities at 0.1% amplitude variation, 0.0001 pixel and with smoothed PRFs. Compare with all selected pixels for the same constructed witnesses. An individual witness failing a limit does not prove no alternative exists under jointly constrained nuisance parameters.

For each witness recompute the full modulated pixel images at 64 cosine phases. Both stars shift according to that hypothesis's detector displacement times cosine, and only the named star varies with its fitted amplitude times cosine. Compare first Fourier coefficients for the two hypotheses in whitened moment units. Predict a mismatch below 1% of the original coherent |a|L in at least 90% of directions per group, d=0.25 empirical. Confirm quadrature by doubling to 128 phases on the first and last direction per group. This checks local validity at the fundamental only. Other harmonics, external pointing information, calibration and photon noise remain outside the theorem.
