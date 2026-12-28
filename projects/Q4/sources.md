# Q4 search record

2026-12-28 UTC. Only documentation and search metadata were used. No real orbital elements or operational tracking records were acquired.

## Before tests

CelesTrak's [format table](https://celestrak.org/NORAD/documentation/tle-fmt.php), [columns explainer](https://celestrak.org/columns/v04n03/) and [GP format notes](https://celestrak.org/NORAD/documentation/gp-data-formats.php) motivated the decimal grids in line 2 inclination and mean motion. A choice to round to nearest on those grids is part of this experiment. Actual upstream encoding and model conversion were not tested.

Crossref metadata searches

- “repeat ground track mean orbital elements rounding mean motion precision TLE repeat cycle errors nodal period J2”
- “Two line element orbital representation precision quantization TLE rounding errors inclination truncation repeat ground track”
- “repeat ground track design J2 mean anomaly ascending node angular rates satellite nodal days”
- “repeat ground track orbit design atmospheric drag perturbation semimajor axis control equator crossing displacement”
- “TLE precision rounding errors satellite two line elements finite decimals quantization Vallado”

Relevant title matches include [Detailed Description of Two-Line Element Orbital Parameters](https://doi.org/10.1002/9781119413585.app5), [Analysis of J2-Perturbed Motion Using Mean Non-Osculating Orbital Elements](https://doi.org/10.2514/6.2004-4853), [Closed-form solution of repeat ground track orbit design and constellation deployment strategy](https://doi.org/10.1016/j.actaastro.2020.12.021), [Multi-objective Optimization Method For Repeat Ground-track Orbit Design Considering the Orbit Injection Error](https://doi.org/10.5028/jatm.v10.913) and [Normalized nodal distance-based J2-perturbed ground-track adjustment with apsidal-altitude constraints](https://doi.org/10.1016/j.ast.2023.108418). The injection-error work is especially relevant because both designs confront uncertain parameters. Our narrow question concerns the separation of two sets of possible scalar closures under a fixed quantizer, with timing defined implicitly. Neither J2 orbit design nor ordinary orbit sensitivity is claimed as original.

GitHub repository searches “repeat ground track J2”, “repeat ground track orbit” located [SunElliot/orbit-design-tools](https://github.com/SunElliot/orbit-design-tools) and [leecy0330/repeat-ground-track-sso-design](https://github.com/leecy0330/repeat-ground-track-sso-design). No external code imported. DataCite “repeat ground track J2 orbit” and “repeat ground track orbit design” timed out. The Google Patents query endpoint returned 503 for “repeat ground tracks satellite nodal drift precision”. Initial arXiv API phrases “repeat ground track J2”, “TLE rounding errors” yielded no useful record in the screened output.

## Follow-up after the overlap proof and narrow-band witnesses

Same UTC date. Crossref searches “quantization rounding repeat ground track orbit secular drift nodal period uncertainty intervals inclination” and “repeat orbit ground track sensitivity mean motion inclination errors atmospheric drag drift” highlighted [Repeat ground track formation control utilizing orbital inclination adjustment](https://doi.org/10.1016/j.actaastro.2026.09.016) and [The inclusion of higher degree and order gravity terms in the design of a repeat ground track orbit](https://doi.org/10.2514/6.1990-2899). The first reinforces the need to isolate inclination changes, and the second identifies physical effects absent from our stress test. The Crossref records for the inclination, injection-error and closed-form design papers lacked abstracts. Detailed method overlap remains unverified.

arXiv exact phrases “orbital element quantization” and “TLE rounding errors” yielded no entries. “repeat ground track” led e.g. to [Analytic frozen and other low eccentric orbits under J2 perturbation](https://arxiv.org/abs/2212.09958), a related dynamics topic. GitHub repository query “repeat ground track drift” had no hits. DataCite “repeat ground track” returned unrelated titles among the first three. Google Patents returned 503 for “ground track repeating orbit uncertainty interval” and “repeat ground track orbit”. An OpenAlex patent-filter attempt for the latter returned 429, so neither endpoint established patent coverage.

Searches were shallow (typically five Crossref titles per query, six GitHub repositories, three DataCite titles and the first few arXiv titles). None of the viewed metadata established the specific paired decimal-encoding overlap test. Conventional event sensitivity, drift compensation and interval overlap are established ideas. The possible contribution is a reproducible numerical boundary and exclusion result for this benchmark. No claim of priority, invention or general validity for operational elements.
