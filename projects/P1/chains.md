# P1 · Exploratory extension to disjoint vacancy shells

2026-12-28 UTC. The single-vacancy calculations are complete. No vacancy pairs or chains have been computed. We use the six-site formula from the main study to predict a new failure of inference from isolated-defect stability. The pair and limiting formulas came from an analytical sketch after the first test.

Use k deleted sites at consecutive multiples of d, with d=(3,0) or (2,1) in triangular basis coordinates. Include d=(4,0) and (3,1) as larger-distance controls. The open chain sits inside a periodic cell large enough to avoid additional contacts across boundaries. No two vacancies share a neighbor. Thus the correction should still vanish to first order on all affinely deformed chains, and the unstrained moment derivative should still be ZᵀH with 6k columns in Z.

1. Predict the matrix ZᵀHZ has identical six-by-six diagonal blocks from the single-vacancy case. For d=(2,1) each consecutive block has a single +3 entry linking index 0 on the earlier ring to 3 on the later ring, numbering anticlockwise from the positive first basis vector. Predict all off-block entries vanish for the other three d. Prove or record disagreement. Compare the matrix to direct geometry-based derivatives and stretch matrices for k=1,2,3,4,6,8,12. Use N=4k+8 and N=4k+12. At k=2, N=16 compare direct all-pair automatic second derivatives and the factorization at identity for every d. Check site energy and gradient agreement between γ=0 and 1/19 at identity and 4% shear, again for k=2, N=16. Check tolerances 10⁻⁸ absolute.
2. Predict the critical inverse γ is 18 for straight or separated controls, and for the bent pair the largest root above 18 of

       1 = (1/(s−6)+2/(s−9)+2/(s−15)+1/(s−18))/2.

   Predict 18.5<s<19. At γ=2/37 the bent pair is unstable and the straight pair stable modulo translations. At γ=1/19 all pairs and isolated vacancies are stable but the bent chain of eight vacancies is unstable. Test negative counts with direct full Hessian spectra through k=3 in the smaller cell, and all other predictions by the reduced operator and a negative or critical displacement witness. Use zero tolerance 10⁻⁸.
3. Predict the largest reduced eigenvalue for bent k increases strictly toward 15+3√2. Seek an analytic proof including the lower estimate 15+3√2−1.5/k suggested by a uniform-amplitude chain witness with alternating signs. Check all k=1 through 64 and k=128,256,512 using the reduced matrix after verifying its geometry. Report the first unstable chain length at γ=1/19. Avoid statements about all vacancy configurations or central-force potentials in general.

The analytic comparison concerns infinitesimal stability of unrelaxed defects. It does not assert nonlinear stability, energy barriers, or behavior of actual materials. Preserve any failed predictions separately.
