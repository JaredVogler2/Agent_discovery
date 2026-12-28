# V1 • Reference stability after a missing measurement

[Draft](draft.md) · [Protocol](protocol.md) · [Development](development.md) · [Secondary confirmation tests](extension.md) · [Sources](sources.md) · [Independent checks](review.md)

Artificial omission of one width moved the start of a short Dog Canyon sample from 1895 to 1898. The unrelated date remained unique after arbitrary removal of up to 56 of 85 reference trees. Both later frames qualified. The first development frame fell below coverage at two sites, leaving the original two-panel comparison incomplete. The archive dates themselves are not challenged.

## Reproduce from numerical extracts

Run in this folder. Tested Python 3.12.14, NumPy 2.3.5, matplotlib 3.10.8. No stochastic analysis. The Pearson and figure files may vary across numerical libraries and renderers.

```sh
sha256sum -c SHA256SUMS
for i in 0 1; do
  python3 -B align.py "$i"
  python3 -B report.py "$i" > "results$i.txt"
  python3 -B independent.py "$i" > "independent$i.txt"
done
python3 -B pearson.py > secondary.txt
python3 -B narrow.py > narrow.txt
python3 -B worst.py > worst.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
```

Panel 0 includes development and the incomplete 1760 frame, retained for exploration. Panel 1 is confirmation. The widths files give frame year, site, tree and 60 integer micrometre widths from year 0 through 59 relative to the frame. Audit files record eligibility. Control columns ft, fs and fr give full-series single-tree stability, site stability and deletion radius. st, ss and sr do the same for the short series. Cases report each deleted index q, ungapped offsets and stability indicators, radius, gap-aware offset and whether the true missing position was optimal at a recovered start. Tied ungapped winners get radius zero. Counts in results files are ordered by subgroup, challenges, distinct targets, distinct indices, gap-aware winners and recovered positions. Pearson control counts are repeated at challenge level. In pearson.csv half denotes passage of the half-panel and site test, match the stable false agreement test. The narrow-width sensitivity is post hoc.

## Source replay

In a fresh copy run `python3 -B retrieve.py 0` then `python3 -B retrieve.py 1` with curl and network access. The incomplete-panel notice for panel 0 is expected. Responses are cached locally under scratch/ and excluded from distribution. The commands regenerate widths, audit tables and [source citations](metadata.csv) including raw file hashes. Compare against SHA256SUMS before rerunning the calculations.

NOAA/WDS Paleoclimatology, International Tree-Ring Data Bank. O'Neill and Fulé, AZ618–623, accessed 2026-12-28 UTC. [Original paper](https://doi.org/10.3390/f14030444). See [individual links and attribution](sources.md) and [metadata](metadata.csv). The public templates request citation. Dataset-specific license fields were blank. No exact coordinates or redistribution license for the source archive is provided.
