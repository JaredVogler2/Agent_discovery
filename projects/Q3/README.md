# Q3 • Regional word-order sensitivity

[Methods note](draft.md) · [Protocol](protocol.md) · [Refinement plan](split-plan.md) · [Source search](sources.md) · [Independent checks](review.md)

Papunesia and North America keep SOV at both standard weighting endpoints. Changing just one and three selected families respectively can displace it. No tested endpoint-agreement region loses its lead under *any* size-only rule with nonincreasing per-record weights and nondecreasing group totals, even allowing a single genus-preserving split or one merger. These are conditional sample properties.

## Replay

Python 3.12.14, SciPy 1.17.0 for the independent numerical check, matplotlib 3.10.8 for the chart. The exact calculations use only standard library modules. No random seeds. Run here.

```sh
sha256sum -c SHA256SUMS
python3 -B audit.py > results.txt
python3 -B crosswalk.py
python3 -B split.py > split.txt
python3 -B independent.py > independent.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
```

Numerical solver displays and chart bytes may vary with versions or fonts. For a fresh source replay first run `python3 -B extract.py > extraction.txt` with curl and network in a new working copy. Download cache scratch/ is omitted. [Source hashes](inputs.csv) allow checking archive identity.

- [Input rows](raw.csv) give WALS ID, macroarea, family, genus, Glottocode, mapped Glottolog root, match status and order. The exact WALS ID remains the unit in all models.
- [Regional results](regions.csv) include initial and final leaders, loss-of-uniqueness and displacement counts, one minimizing family set and resulting winner, first common λ crossing, and counts. Blank numeric fields denote no qualifying change. Models are family, seventh (include no-dominant), genus (nested), matched (original grouping on matched records) and root (Glottolog). [Detailed margins](margins.csv) are initial leader minus rival. [Rules](rules.csv) supplies size-only counterexamples with strictly negative margins.
- [Matched group changes](crosswalk.csv) give one-to-many mappings in both directions. [Split results](refine.csv) give worst-case groups, weights and totals. Weights may include absent original sizes as intermediate ratio constraints. This leaves the optimum unchanged because adjacent ratios compose. The split count includes all possible two-way divisions of a single family across a region, counting a division and its complement once.
- [Synthetic checks](results.txt) exercise the ratio recursion on 625 count vectors. The [split run](split.txt) compares the subset program to enumeration for 243 synthetic cases and lists the three-way division.

## Data license

Derived data released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) with attribution to Dryer and Haspelmath (eds.), [WALS](https://doi.org/10.5281/zenodo.23010827), and Hammarström, Forkel, Haspelmath and Bank, [Glottolog](https://doi.org/10.5281/zenodo.15525250). [Sources](sources.md) documents the release metadata discrepancy, exact tags, transformations and citations.
