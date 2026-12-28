# Station file comparison • 2026-12-28 UTC

The lead checked the fixed-width extraction against [NOAA station CSV files](https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/). The formats draw on the same observing system. This tests file parsing and screening, without addressing instrument bias or homogenization.

Run `python3 source_check.py inputs/days.csv replication/days.csv` from this directory with network access. Historical revisions can affect hashes. [First pass](source_primary.csv) includes a service failure for Salt Lake City. The [second pass](source_replication.csv) includes that station's retry and the replication sites. Across the 16 successful files all 75,200 decisions matched, as did all 75,198 accepted temperatures, including the pivotal June 17, 2021 Salt Lake City reading. Each comparison tests values after screening. It does not check the reason assigned to rejected values.

## Second panel

Before seeing primary analyst interpretations of the second panel, the lead applied the first reviewer's code with the registered site and file substitutions. Run `sh check_second.sh` and compare to [the transcript](second-check.txt). Of 140 pair-years, 98 agree strictly at both endpoints. Buffalo versus Boise in 2024 changes from −2 days at both endpoints to +1 at four interior starts, including consecutive starts. Total exceedance differences remain negative. Inclusive comparison eliminates this reversal and the narrow pool yields three different pairs. The existence result repeats under the registered rule. Its dependence on strict thresholding warrants explicit attention.
