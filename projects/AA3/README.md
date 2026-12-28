# AA3 • Persistent ice outside a one-to-one match

**Both primary predictions passed.** Even allowing local reassignment within a 40 m square radius, one-to-one matching leaves 23.8872 km² in 1973→2010 and 13.9612 km² in 2010→2016 outside the matched identity on the 20 m grid. Both quantities count ice mapped in **both** releases. They measure a limitation of spatial identity tracking. They provide no estimates of physical retreat.

[Research note](manuscript.md) · [Credits and data license](credits.md) · [Prior work](sources.md) · [Independent audit](review.md)

The [protocol](protocol.md), 15333a1, preceded synthetic and inventory tests. [Freeze](freeze.md) and [follow-up plan](attribution-plan.md), dd3e49c, preceded transfer and supplemental diagnostics. One directional bound missed the adaptive 80% target in development.

## Replay

Bash and CPython 3.12.14. [Pinned packages](requirements.txt) include NumPy and SciPy for offline calculations, Matplotlib for the plot, and Shapely (GEOS 3.13.1) and pyshp for fresh extraction. No reprojection is performed. To replay from source copy the Python files to an empty folder. Compare the SHA-256 and results against the archived files to detect revisions. For offline analysis keep all tables and omit the network commands.

~~~bash
set -e
python3 -B synthetic.py > synthetic.txt

# Network, optional if using the archived pattern tables and record dictionaries
python3 -B extract.py dev > dev-source.txt
python3 -B extract.py transfer > transfer-source.txt

for era in dev transfer; do
  python3 -B analyze.py "$era" > "$era-results.txt"
  python3 -B attribution.py "$era" > "$era-attribution.txt"
  python3 -B independent.py "$era"-{base,record,shift,fine}-*.csv > "independent-$era.txt"
done
python3 -B figure.py

# Optional network audit of the original vector files
python3 -B scanline.py > scanline.txt
~~~

## Data dictionary

* [GLAMOS credits](credits.md) apply to all modified derivatives. Source URLs, SHA-256, duplicate label and overlap counts are in [development](dev-source.txt) and [transfer](transfer-source.txt) logs. The network programs open public ZIPs in memory. No original polygons are stored.
* Each dev or transfer year table maps one-based source record numbers to a within-release integer ID, literal string label, Parent1973 if present, projected polygon area in square meters, and counts of centers on three grids. The same numerical IDs across years do not imply a link.
* In a grid/radius CSV, a and b are the two original labels. L and R give space-separated alternative labels from each map. The n centers sharing that pattern contribute at most n total credit. Interior counts those whose entire neighborhood is inside both masks. Base, shift and fine refer to 20 m centers, 20 m corners and 10 m centers, respectively. Record means the base grid using distinct source records as separate labels.
* Results tables report lost cells, area and fraction, retained cells (optimum), integer LP upper bound on retention, and an intentionally overcounting relaxation. Matching tables list one attaining choice. Equally good choices may differ across solvers. Components are ordered by loss. Contributor tables give singleton-side deficits and the support counts for each opposite-side ID, which can overlap. Raw string and normalized link summaries are in each results and attribution log respectively.
* Synthetic controls use NumPy default_rng(4129) for the ternary cases. All other evidence is deterministic. The independent program validates a primal point and integer-scaled dual against the full constraints. The separate scanline audit checks the source geometry against base masks and zero-radius counts.
