# S2 • Low fireball speeds and measurement stage

[Catalog note](draft.md) · [Initial registration](protocol.md) · [Terminal follow-up](terminal-plan.md) · [Sources](sources.md) · [Independent review](review.md)

In 2015–25 three JPL component norms were below 11.2 km/s. The peak scenario placed one below escape, one above and one on either side depending on the allowed inputs. In a separate population of 822 paired EFN fireballs, three had modeled peak speeds strictly below escape while their fitted no-atmosphere initial speeds were strictly above at every bearing. This missed the predicted count of five. The two catalogs cannot establish a prior capture orbit.

## Reproduction

Python 3.12.14 standard library, Matplotlib 3.10.8 for the chart. No random draws. The [NASA/JPL Solar System Dynamics extract](jpl.csv) was downloaded 28 December 2026, restricted through 2025 and converted to CSV. [CDS metadata](https://doi.org/10.26093/cds/vizier.36670157) did not provide clear bulk redistribution terms for the European Fireball Network data. Use the two public VizieR queries in [retrieve.py](retrieve.py) to populate an external cache. The online step is unnecessary when the cache is present.

```sh
set -e
python3 -B retrieve.py /tmp/S2 efn terminal
python3 -B catalog.py > catalog.txt
python3 -B pair.py /tmp/S2/efn.csv > pair.txt
python3 -B independent.py /tmp/S2/efn.csv > independent.txt
python3 -B terminal.py /tmp/S2/efn.csv /tmp/S2/terminal.csv > terminal.txt
python3 -B lastcheck.py /tmp/S2 > lastcheck.txt
XDG_CACHE_HOME=/tmp/s2cache MPLCONFIGDIR=/tmp/s2mpl python3 -B figure.py
```

Compare normalized EFN file hashes printed by retrieve.py against [sources.txt](sources.txt). Only to inspect a later JPL vintage, run `python3 -B retrieve.py /tmp/S2 jpl` once and compare the printed digest. Use the frozen local jpl.csv for exact replay as old entries can change. JPL processing and the chart run offline from repository files. [Licenses and attribution](sources.md).

- [earth.py](earth.py) implements component enclosures, direction-free bounds and corner checks. [cneos.csv](cneos.csv) has one derived line per supplied vector. Nominal uses rotation at the central location, raw omits rotation, sign uses the primary enclosure, free discards direction, entry also discards observed geometry and literal uses each field's final displayed digit. The lower and upper energy fields are in km²/s². Low and high are speed margins in km/s. Min_corner and max_corner are attained margins from [catalog.py](catalog.py). Need is a lower bound on a favorable speed increase, not a fitted drag loss.
- [stage.csv](stage.csv) records paired counts from [pair.py](pair.py). P, N and Q indicate positive, negative and unresolved. Initial comes first in each two-letter column. Remaining columns count peaks still strictly below after adding the labeled increment. [witness.csv](witness.csv) contains derived bounds and case identifiers for strict reversals only.
- [terminal.txt](terminal.txt) gives follow-up counts from [terminal.py](terminal.py), with signs ordered initial, peak and terminal. The location classes use heights for a descending-track proxy. [lastcheck.txt](lastcheck.txt) checks the selected cases separately. [independent.txt](independent.txt) checks the primary comparison using position perturbation bounds.
