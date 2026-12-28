# Full-year rankings under unobserved threshold crossings

[Exploratory plan](gaps-protocol.md) • [Results](gaps.csv) • [Code](gaps.py) • 2026-12-28 UTC

No pair-year passed the registered complete-day coverage rule. This analysis asks a different question on the already-seen 2022–24 grid. If each invalid tick might independently cross its station threshold, can a full-year ranking be identified? We use every valid reading, including the valid parts of incomplete hours.

For an origin j, subtract B's exceedance count from A's. Let lⱼ and uⱼ be this difference with all unavailable values set against A and in favor of A respectively. Every intervening integer can be reached by changing one binary entry at a time, independently across calendar phases. The sum of these ten differences is the reference difference in tenths of an hour. For example, The Battery minus Sandy Hook in 2022 ranges from −22.1 to +36.2 hours.

To see whether an hourly positive difference could reverse a negative reference, take the smallest positive feasible value at this origin and the lowest endpoints everywhere else. Require uⱼ≥1 and max(1,lⱼ)+Σᵢ≠ⱼ lᵢ<0. Negate and exchange the interval ends to test the reverse. A reversal is forced only if the origin interval and the interval for the sum have strictly opposite signs throughout. Necessity follows because the integer completion grid is connected by single steps. A change of orientation must pass through a zero. The same argument proves sufficiency of checking just the extreme full sums and origin endpoints.

For every pair-year, both full-year reference signs were possible. All 90 common hourly origin comparisons admitted a reversal, and none required one. This describes logical possibilities under unconstrained completions. Actual tide dynamics can exclude such assignments. It cannot be interpreted as evidence of 90 observed reversals.

In a synthetic check on triples of intervals with endpoints in −2..2, direct enumeration confirmed all 10,125 phase decisions. Treating the origin and the full sum as independent produced 996 false positives. That relaxation happened to give identical possibility flags on this field panel.

Run `cd projects/J2 && python3 -B gaps.py` with CPython 3.12.14. Output columns phase_low and phase_high use hours, ref_low_tenths and ref_high_tenths use tenths of hours, and the final columns denote joint possibility, necessity and relaxed possibility. No random sampling. Input is the derived [NOAA category archive](snapshot/categories.csv).
