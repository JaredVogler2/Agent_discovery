# K2 • Do concentration summaries identify a change in marginal ice extent?

2026-12-28 UTC. Before registration inspected NOAA/NSIDC Version 6 user guide, directory indexes and product metadata. No grid arrays or numerical outcomes read. The elementary two-aggregate inequality alone does not warrant a study. A sharper test asks when global ice area becomes redundant after publishing nearby concentration cutoffs, and whether a local first moment of the unresolved band restores information.

## Field panel and input checks

Use [NOAA/NSIDC G02202 V6](https://doi.org/10.7265/b18j-z797) monthly individual files, nominal 25 km north and south grids from [NOAA](https://noaadata.apps.nsidc.org/NOAA/G02202_V6/). Target February, May, August and November in each year 2006 through 2009. F13 ends December 2007, F17 begins January 2008, as documented in the user guide. Avoid March given the documented 2008 gap. Primary comparison 2008 minus 2007 (8 contrasts). Adjacent same-platform controls 2007 minus 2006 and 2009 minus 2008 (16 contrasts). Require every file, else report incomplete panel. No substitutions. These compare two monthly products in different years. They cannot distinguish platform effects from interannual ice variation.

Use the integer bytes of cdr_seaice_conc_monthly, concentration in percent from 0 through 100, with all other values invalid. For each hemisphere retain a common mask across all 16 grids of valid concentration, static ancillary surface_type ocean code 50 and outside the union of F13 and F17 Arctic pole holes (polehole_bitmask values 8 or 16 set). Check dimensions, coordinate alignment where supplied, ancillary latitude and platform filenames. If metadata conflict with the guide, log and reconcile before analysis. No ice is assigned to missing cells. The estimand uses the thresholded monthly concentration grid directly, and therefore differs from averaging daily extents and from official Sea Ice Index releases.

Correct cell area for polar stereographic distortion using EPSG 3411/3412 per the guide. Approximate area by nominal 625 km² divided by projection areal scale at cell center, rounded to nearest 1 km² per cell, with a separate equal-cell sensitivity. Archive weighted and unweighted per-concentration histograms, provenance and checksums. Treat each 1 km² as a freely assignable unit with integer concentration given the summaries. This yields exact identification limits for that histogram model. They are conservative when the original unequal grid cells cannot be split, and do not account for uncertainty in the satellite retrieval. The equal-cell control is exact over unrestricted equal-weight cells.

## Algebra and released summaries

Call E the total units at ≥15%, S the sum of integer concentrations across those units (ice area times 100), and M units at 15–79% inclusive. M is the areal extent of the concentration-defined marginal ice zone, not the ice area contained in it. Treat the other cells as outside the target. Do not use spatial coherence, hidden counts or other moments to infer bounds.

1. Aggregate-only release (E,S). Predict max(0,ceil((80E−S)/65)) ≤ M ≤ min(E,floor((100E−S)/21)).
2. For bracket δ=1..10 let a=80−δ and b=80+δ. Release E and extents ≥a and ≥b. These determine low-bin mass L in [15,a), bracket B in [a,b) and high H in [b,100]. Bracket alone gives L through L+B.
3. Add S to the bracket counts. For x=M−L, the unknown bracket contribution T lies between 80B−δx and (b−1)B−δx. The remainder S−T lies between 15L+bH and (a−1)L+100H. Intersect all constraints with integer 0≤x≤B. Predict that S adds exactly zero information if the entire envelope from x=0 through x=B is feasible. Test whether this happens in practice.
4. Instead release T, the ice-area numerator just within the bracket, in addition to the same three counts. Use its two inequalities directly. The global S may be retained since it only checks the exterior. Predict sharp bounds, including exact recovery at δ=1. Replacing S by T is a same-number-of-summaries comparison at each fixed δ, not an assumption that all brackets are jointly known.

At each date use only stated release information. For changes subtract extrema in opposite directions. Identify a strict sign only if zero is excluded. Strict ambiguity means lower < 0 < upper. Report boundary ties and control comparisons separately. The target itself is excluded from the released thresholds.

## Checks and failure criteria

Exhaust nondecreasing lists of 0 through 7 integer units from a reduced concentration range 1..10, target below 6 and δ=1,2,3. Group by each released signature, enumerate attainable M values directly and check both predicted endpoints and every integer between them. Include empty, pure, and boundary cases. Any discrepancy, field exclusion of the actual M, or δ=1 local failure rejects the corresponding calculation. For unrestricted original percentages, provide a proof of sharpness and a witness method. Report maximum errors, sample sizes and counts. No random seeds or inferential tests.

- Predict aggregate-only bounds allow both change directions in all eight primary comparisons. A single exception fails that statement.
- At δ=5 predict that the global S leaves bracket-only endpoints unchanged in all 16 primary date-hemisphere rows and that the local T strictly narrows at least one interval. Check both statements separately. Report the number of signs recovered across δ, any δ where the local release strictly improves sign identification over global S, and contrary cases.
- Separately predict at least one primary comparison with δ≥2 where the local area identifies a sign but the global area cannot. This may fail despite tighter level bounds. Report controls and equal-cell sensitivity without changing the primary forecasts. Guard against outcome selection by tabulating all month pairs and all ten brackets. Do not interpret percentages of these contrasts as climatological rates.
