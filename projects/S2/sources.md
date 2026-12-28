# S2 • Source record

2026-12-28 UTC. Searches used Crossref query.title (seven records), arXiv all-field queries (ten), DataCite (eight) and first-page GitHub repository results. The narrowly overlapping records below include full papers where identified. Metadata-only hits were used for triage. No priority judgment is supported.

## Input records and rights

**NASA/JPL Solar System Dynamics, Fireball and Bolide Data**, retrieved 28 December 2026. [API request](https://ssd-api.jpl.nasa.gov/fireball.api?vel-comp=true), [v1.2 documentation](https://ssd-api.jpl.nasa.gov/doc/fireball.html), [CNEOS table notes](https://cneos.jpl.nasa.gov/fireballs/) and [introduction](https://cneos.jpl.nasa.gov/fireballs/intro.html). The introduction describes peak brightness but also pre-impact velocity, while the API labels components entry velocities in Earth-centered coordinates. The table notes specify an Earth-fixed frame. The 2024 and 2025 API label changes do not establish the actual epoch. We treat Earth-fixed components as rotating-frame velocities under a declared peak interpretation, then relax direction and height. The JPL impact energy is a transformation of radiated energy, so it cannot independently identify speed loss.

[SSD FAQ](https://ssd.jpl.nasa.gov/faq.html) considers data public domain and requests credit. This project is unaffiliated with NASA, JPL and Caltech. [Fair use](https://ssd-api.jpl.nasa.gov/doc/) calls for caching, sequential access and limiting requests. A single archived query was converted to CSV, preserving field strings and replacing nulls with blanks. [Extract](jpl.csv) retains 1,050 records through 2025. The API included vel in addition to vx,vy,vz. We use the component norm for the main threshold and separately count vel classifications. This is one snapshot of a revisable catalog.

**European Fireball Network (EFN)**. Borovička et al. (2022), [paper I](https://arxiv.org/abs/2209.11186), [publication](https://doi.org/10.1051/0004-6361/202244184), [paper II](https://arxiv.org/abs/2209.11254), [VizieR catalog J/A+A/667/A157](https://doi.org/10.26093/cds/vizier.36670157). Read both preprints, especially the velocity model and catalog descriptions in paper I. Vinf is the fitted no-atmosphere speed at the beginning, Vmax the fitted speed at maximum brightness and Vter the fitted speed at the final velocity measurement. The beginning, peak and endpoint heights refer to WGS84. Speed fits share data. Vmax may be extrapolated. The paper describes uneven detectability by speed, mass and weather. The network's cm-scale sample differs from government sensor events.

[VizieR Harvard schema](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FA%2BA%2F667%2FA157&-out.all&-out.max=0) and the two selected queries in [retrieve.py](retrieve.py) worked. The [CDS catalog viewer](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/667/A157) loaded but Strasbourg FTP-style ReadMe, ASU and TAP access attempts failed (404 or 503). The A&A PDF route returned 403. DataCite directs users to [CDS terms](https://cds.unistra.fr/vizier-org/licences_vizier.html), which returned 404, also at mirror paths. To avoid assuming redistribution rights, the repository supplies retrieval instructions, hashes, aggregate outputs and derived comparisons for three named cases. No bulk EFN inputs are redistributed. [Normalized hashes](sources.txt) omit volatile ASU response metadata. The first query used only Code, Obs.date, Phi-beg, H-beg, Phi-max, H-max, Vinf, e_Vinf and Vmax. Terminal data were separately retrieved after follow-up registration.

[GeographicLib constants](https://raw.githubusercontent.com/geographiclib/geographiclib/main/include/GeographicLib/Constants.hpp) and [AHRS WGS84 description](https://raw.githubusercontent.com/Mayitzin/ahrs/master/ahrs/utils/wgs84.py) confirm the selected ellipsoid, rotation and gravitational parameter. NGA pages returned 503 and the rendered AHRS documentation returned 403.

## Closest comparisons

- [Clark et al. (2016)](https://arxiv.org/abs/1602.03123) discuss the 2008 July and 2014 June US Government events and model deceleration and uncertainty for potential temporary capture. These historical cases informed the screen. Our claim concerns different events and a paired sign test, without orbit reconstruction.
- [Peña-Asensio et al.](https://arxiv.org/abs/2508.01454) describe the Earth-fixed components and evaluate CNEOS error dependencies. [Duran and Loeb](https://arxiv.org/abs/2609.06745), Sections 3.3, 4.3 and Appendix A.4, already compare stages in 822 EFN records, report a median Vinf−Vmax of 0.9935 km/s and examine an empirical drag model. They stress that the different sources do not support a common deceleration correction. Their main orbital threshold is solar. We ask which paired Earth-local signs differ even allowing arbitrary bearings. A constant speed increment is only sensitivity.
- [Fireball flux code and notes](https://github.com/aneeshkaravadi/fireball-flux) already treat the conflicting epoch descriptions, dynamic pressure and fragmentation. [A dataset mirror](https://github.com/datasets/fireballs) documents JPL reuse and coverage. DataCite metadata for [Fireballs that fly upward](https://doi.org/10.5281/zenodo.25706820) describe rounding-resistant radial anomalies and component sign errors affecting solar orbits. That work informed the upward diagnostic. It is a different target from the local escape-speed comparison.

## Search before testing

[Crossref](https://api.crossref.org/works) query.title

- fireball NASA CNEOS slow meteors atmospheric entry velocity Earth escape speed US government sensor deceleration
- velocity uncertainties bolide data CNEOS USG impact speed deceleration interstellar meteoroid measurement
- low velocity meteoroids possible temporarily captured orbiters natural Earth satellites slow fireball CNEOS
- low speed bolides meteor database sub escape velocity false temporary capture fireball USG sensors minima speed
- low speed meteors geocentric velocity below escape velocity drag deceleration meteoroids minimoon terrestrial fireballs
- Data on 824 fireballs observed by the digital cameras of the European Fireball Network (one record)

This also identified [reliability-based filtering](https://doi.org/10.31223/x55b72) and [an assessment of interstellar claims](https://doi.org/10.1051/0004-6361/202449569).

- [arXiv](https://export.arxiv.org/api/query) all-field queries `"CNEOS" AND "velocity"`, `"fireball" AND "temporarily captured"`, `"CNEOS" AND "escape velocity"`, `"824 fireballs"` gave the full-text sources above.
- [GitHub](https://api.github.com/search/repositories) `"CNEOS" "fireball" "velocity"` empty, `CNEOS fireball` located the two projects above, `"EFN" "fireballs"` empty.
- [DataCite](https://api.datacite.org/dois) `titles.title:"fireball" AND "CNEOS"` and `titles.title:"824 fireballs"` located the above records. The Zenodo endpoint for 25706820 returned 403. `titles.title:"meteors" AND "escape velocity"` timed out. The [CAMO and EMCCD dataset metadata](https://doi.org/10.5281/zenodo.19615720) had no usable description in the returned DataCite fields.
- [Google Patents](https://patents.google.com/) xhr `"meteor" "velocity" "fireball" "atmospheric entry"`, `"bolide" "velocity" "deceleration"`, `"meteor" "velocity" "minimum" "satellite" "impact"` returned 503.

## Actual-result rechecks

Crossref `atmospheric deceleration European Fireball Network faint fireballs initial speed velocity maximum brightness Earth capture`, `low velocity Earth impacting meteoroids temporarily captured natural satellite meteors minimum entry velocity`, `April 19 2018 CNEOS 10.9 low velocity fireball temporary capture meteoroid bolide`, and `preatmospheric terminal velocity meteor fireball deceleration peak brightness initial velocity EFN 824` recovered the EFN papers, earlier CNEOS studies and [impact velocity distributions](https://doi.org/10.1016/j.pss.2020.104869).

- arXiv `"EN081017_183306" OR "EN270918_215123" OR "EN081018_195513"`, `"2018-04-19" AND "CNEOS"` and `"meteor" AND "terminal velocity" AND "maximum brightness"` returned no matches. `"CNEOS" AND ("low velocity" OR "deceleration")` located a different 2024 Iberian event. The three EFN codes were also searched in the downloaded paper text. Metadata searches have poor coverage of individual event codes.
- GitHub `"fireball" "earth escape" meteoroid` and `"fireball" "deceleration"` empty. DataCite `titles.title:"meteor" AND "temporarily captured"` empty. `titles.title:"fireball" AND "terminal velocity"` returned other individual events, including [Annama](https://doi.org/10.5281/zenodo.24209252).
- Google Patents xhr `"meteor" "entry speed" "satellite" "atmosphere"`, `"meteor" "luminous" "velocity measurement" "fireball"`, `"meteor" "terminal velocity" "brightness" "trajectory"`, `"fireball" "deceleration" "entry velocity"` and regular search `meteor fireball speed measurement` returned 503. Justia Patents and FreePatentsOnline `meteor speed fireball` returned 403.

The result is a small catalog audit with paired worst-case examples. Neither the importance of deceleration nor the need for a defined velocity epoch is new. No claim to priority, patent coverage or a newly discovered satellite follows.
