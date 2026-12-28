# AD3 · Last fossil detections in overlapping windows

[Methods note and proof](draft.md) · [Protocol](protocol.md) · [Sources and licence](sources.md) · [Independent review](review.md)

Under proportional detection odds an interval-aware terminal test can be sharper than a test based on visibly separated windows alone. The registered field comparison changed one nominal decision. No pair passed Holm correction. Shared exposure does not ensure proportional odds when detections saturate.

## Reproduction

Run `sh replay.sh` from this directory. Tested with Python 3.12.14 and Matplotlib 3.10.8 for plotting. Standard-library arithmetic for every statistical calculation. The Markov and allocation calculations are exhaustive, so no random seeds are needed. Different plotting libraries and fonts may affect the figure hash.

* `python3 -B field.py > field.txt` reads the [windows](windows.csv) and computes [pair results](pairs.csv). Protocol registered at 0b06ae9 before scoring. Original column numbers identify samples and numeric taxon headings correspond to [taxon rows](taxa.csv). A value of one denotes presence. The block column specifies prior eligibility, test or outside. Modes main, merge and midpoint respectively retain intervals, collapse identical endpoints by presence union and use point mid-heights.
* In the pair table A is tested for an earlier endpoint than B. discordant and B_only are n and b. T is the observed guaranteed count and m the forced set size. p_count uses T directly, p1 uses m, and p2 allows a twofold range in conditional B-to-A odds. The last two fields apply Holm within each full directed family. Missing A gives T = 0 in the main code and all tests return p = 1 when either label has no discordance.
* `python3 -B check.py > check.txt` enumerates allocations and odds extremes. `python3 -B simulate.py > simulation.txt` writes [exact probabilities](simulation.csv). span is the interval length on a unit grid. A_first and B_first condition on recording both taxa. Other fields are unconditional probabilities of recording both, observing both discordant labels, and rejecting with the count-only, exact proportional-odds and sensitivity tests. `python3 -B saturation.py > saturation.txt` checks a specific conditional allocation after the main analysis.
* `python3 -B independent.py > independent.txt` and `python3 -B compare.py > compare.txt` regenerate alternative calculations and compare the results. `python3 -B figure.py` draws the [illustration](figure.png). The [hash manifest](SHA256SUMS) covers inputs, scripts and derived evidence.

### Optional extraction

The archived binary panel is adapted from Witts et al. (2016), [Supplementary Data 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC4894978.1/ncomms11738-s2.xlsx), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [full credit](sources.md). With openpyxl 3.1.5, run `python3 -B extract.py > extraction.txt` to download, verify and transform the source, or pass a local workbook path as the first argument. The spreadsheet hash is checked before output. Public archive revisions could prevent byte-identical retrieval.
