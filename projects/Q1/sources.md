# Q1 • Source and novelty log, 2026-12-28 UTC

## Data

The [official release page](https://www.intcal.org/curves.html) links both downloads. We used the first three fields only, calendar BP, conventional radiocarbon age and reported age sigma. Authors and DOIs were checked in the file headers. [Hashes](curves.sha256) identify the retrieved versions. We supply retrieval code because an explicit redistribution license for the tables was not apparent. The six synthetic readings in the focal case are search outputs. They are unrelated to measured archaeological material.

* Reimer et al. (2020), [The IntCal20 Northern Hemisphere radiocarbon age calibration curve (0–55 cal kBP)](https://doi.org/10.1017/RDC.2020.41). [Atmospheric table](https://www.intcal.org/curves/intcal20.14c).
* Heaton et al. (2020), [Marine20—the marine radiocarbon age calibration curve (0–55,000 cal BP)](https://doi.org/10.1017/RDC.2020.68). [Marine table](https://www.intcal.org/curves/marine20.14c).

## Initial screen

Crossref queries included “shared marine radiocarbon reservoir corrections paired terrestrial marine samples Delta R calibration chronological Bayesian Marine20”, “IntCal20 correlation calibration curve errors uncertainty multiple dates common correction posterior Marine20”, “Bayesian marine reservoir effect paired terrestrial radiocarbon dates delta R Soulet ResAge Heaton”, “R package calculate delta R paired radiocarbon reservoir offset uncertainty calibration marine terrestrial pairs software” and “radiocarbon calibration dependence curve uncertainty covariance wiggle matching multiple measurements Bayesian”.

* [Jones & Nicholls, Reservoir Offset Models for Radiocarbon Calibration](https://doi.org/10.1017/S0033822200031684), explicitly warn against varying a shared reservoir parameter independently among determinations. Our ΔR is common throughout, and we vary assumptions on the underlying calibration curve.
* [Muzikar & Heaton, Wiggle Matching with Correlations](https://doi.org/10.1017/RDC.2021.106), incorporate covariance under multivariate normality for a calendar-spaced sequence. The question of dependence is established. We test exact deterministic compatibility of coeval pairs with unknown spacings.
* [Heaton et al., A Response to Community Questions on the Marine20 Radiocarbon Age Calibration Curve](https://doi.org/10.1017/RDC.2022.66), address the meaning and estimation of local ΔR. [García-Escárzaga et al.](https://doi.org/10.1017/RDC.2025.10175) use Bayesian modeling to study marine reservoir effects in northern Iberia. Our synthetic inputs cannot establish comparable regional effects.
* arXiv queries “marine reservoir correction”, “IntCal20” and “radiocarbon calibration” yielded no close title. Crossref surfaced a [polar-region preprint](https://doi.org/10.31223/X5P92G). Our example is restricted to a conventional Marine20 model.
* GitHub repositories “marine radiocarbon reservoir correction”, “IntCal20 calibration radiocarbon”, “marine reservoir age radiocarbon” found calibration tools including [calibrar14ages_surfacesediments](https://github.com/Paleobiogeochemistry/calibrar14ages_surfacesediments), described as using a regional time-mobile reservoir. DataCite “Marine20 reservoir correction curves” and “IntCal20 Marine20 calibration curves” returned applications including [DepthChron](https://doi.org/10.5281/zenodo.24424596). Direct official files above were preferred.
* Google Patents query endpoint returned HTTP 503 for “radiocarbon reservoir correction calibration” and “"radiocarbon" calibration age”.

## Actual-result check

Crossref “common marine reservoir corrections uncertainty correlated curve errors paired radiocarbon Delta R Marine20 OxCal”, “radiocarbon calibration curve covariance IntCal20 posterior realizations simultaneous wiggle matching” and “marine reservoir effect Delta R paired samples calibration uncertainty offset calculation Reimer Reimer deltar” returned the above Marine20 guidance, a [reservoir database](https://doi.org/10.1017/S0033822200038339) and the [IntCal20 statistical methodology](https://doi.org/10.1017/RDC.2020.46). Rechecking the closest abstracts confirmed that a general warning about shared error is already in the literature. The candidate contribution is the exact connectivity check on these table versions, together with a synthetic incompatibility certificate and minimum inter-date error spread.

arXiv “radiocarbon marine reservoir”, “calibration curve uncertainty” and “interval stabbing” found related generic optimization work including [cardinality-constrained interval stabbing](https://arxiv.org/abs/2611.34089). Interval intersection and one-dimensional minimization alone are elementary. GitHub “deltar radiocarbon” and “marine20 calibration” found [teemour/deltaR](https://github.com/teemour/deltaR), described as an R package for estimating ΔR. The README endpoint returned 404. DataCite “radiocarbon paired terrestrial marine Delta R” returned no hits. Google Patents “"radiocarbon" "reservoir" marine calibration” returned 503 again.

These were short title, metadata and abstract screens, generally the top five results. Software was not audited for equivalent features. Prior art and patent coverage remain incomplete. No priority or patentability claim.
