# Ecology and statistics scouting, 2026-12-28 UTC

Each score runs from 1 (weak) to 5 (strong) in order of significance, plausible novelty, feasibility and ability to separate rival explanations. These are judgments at screening.

|ID|Question|Score|Status and rationale|Next test|
|---|---|---|---|---|
|A1|Can pooled richness force temporal dissimilarity above all pairwise minima?|4/3/5/5|Shortlisted. Incomplete historical records make changes hard to interpret. Exact finite witnesses seem feasible.|Enumerate all binary incidence matrices up to four species and five surveys for paths and stars.|
|A2|Can uneven survey effort alone reverse year-on-year species richness trends in BioTIME?|5/2/3/2|Parked. Detection histories and effort may be confounded.|Compare paired standardized subsets against full records.|
|A3|Can publication rounding reverse the sign of an inverse variance meta-analysis?|3/2/5/4|Parked. Straight interval propagation may suffice.|Compare exact interval extrema to all admissible reconstructed contingency tables.|
|A4|Can missingness at a single station explain an apparent spatial trend in environmental exceedances?|3/2/4/3|Parked. Missingness mechanisms may remain indistinguishable.|Withhold complete station histories and evaluate worst-case rank intervals.|

## A1 working argument

Treat each survey as a vertex with observed species count r(v). Join comparisons as a forest. Let G be the number of distinct species across **all** surveys, with max r ≤ G ≤ sum r. For edge e = uv let c(e) be overlap. With positive denominators, weighted total Sørensen dissimilarity is the sum of w(e)[1 − 2c(e)/(r(u)+r(v))] for nonnegative weights. This counts all compositional dissimilarity, including richness differences.

Candidate sharp constraints on integer overlaps:

- max(0,r(u)+r(v)−G) ≤ c(e) ≤ min(r(u),r(v)).
- sum c ≤ sum r − G.

Root each component. A child can add at most its count minus the parent overlap to the accumulated union. Summation gives the global constraint. Conversely process parents first. At each child select c members of the parent and fill remaining positions from outside the parent, using globally unused species first. The lower edge bound guarantees enough outside species. Roots select unused species first too. Thus the final union has size min(G,sum r − sum c), exactly G. No unprocessed edge imposes a second parent constraint. Starting at lower bounds, increase overlaps in descending order of 2w(e)/(r(u)+r(v)) until the global budget or all capacities are exhausted to minimize dissimilarity. An exchange of one unit from a lower weight per unit to a higher available one cannot worsen this solution. Lower bounds alone maximize dissimilarity.

The independent edge baseline misses the pooled constraint when three counts are all two and G = 3 on a three-vertex path. Identical adjacent surveys would imply only two pooled species. The minimum equal-weight mean dissimilarity predicted here is 1/4. This remains exploratory. A single feasible overlap vector outside the constraints or an unrealizable vector inside them would refute exactness. Cycles are excluded. Detection error prevents attributing compositional change to actual extinction.

## Search record, 2026-12-28 UTC

- Crossref DOI metadata for [Baselga](https://doi.org/10.1111/j.1466-8238.2009.00490.x) on turnover and nestedness led via its references to [Almeida-Neto et al.](https://doi.org/10.1111/j.0030-1299.2008.16644.x) on nestedness. GitHub search `betapart` led to [beta.temp](https://github.com/cran/betapart/blob/master/R/beta-temporal.R), whose input checks require matching site and species names. The proposed bounds use counts without matching species identities.
- Dataset lead [BioTIME](https://doi.org/10.1111/geb.12729) verified by Crossref metadata. No records used. Home page returned 503 and DataCite query `BioTIME` timed out.
- Europe PMC `TITLE_ABS:("beta diversity" AND (bounds OR constraints) AND richness)` yielded 25 hits. `SRC:PPR AND TITLE_ABS:("species turnover" AND richness)` yielded 91, including [a Santiago flora preprint](https://doi.org/10.21203/rs.3.rs-11773461/v1). First six titles in each gave no direct match. Direct bioRxiv search returned 403, OpenAlex keyless budget exhausted and Crossref keyword search timed out.
- Google Patents `species turnover richness` returned [river/lake recovery assessment](https://patents.google.com/patent/CN118260538B/en). Narrowing to `"beta diversity" "species richness" "turnover"` returned 18 results, including [image texture estimation](https://patents.google.com/patent/US9858661B2/en). Leading titles and snippets concern monitoring and detection. No claim-level clearance attempted.
- The strongest rival is a direct application of classical spanning-tree upper bounds on union probabilities (Hunter) with greedy allocation. Before claiming originality check sharpness constructions for tree marginals and prior ecological applications. This limited search establishes no novelty or publishability.
