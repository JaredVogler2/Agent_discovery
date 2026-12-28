# J3 · Comparing carrier delays when cancellations have a cost

[Registered plan](protocol.md) at 222d6d2 · [Research draft](manuscript.md) · [Search and data rights](sources.md) · [Independent review](review.md) · [Summary](results.txt)

Both registered predictions held on 2024 reporting-carrier records. Eight of 28 matched comparisons reversed at 360 minutes and two survived every individual month or route omission. Two **different** pairs survived heterogeneous penalties at equal weights. None passed the joint weight and penalty test. These are scheduled-flight comparisons on different matched panels.

## Reproduction

Run in this directory with CPython 3.12.14, Linux and the standard library alone. Keep assertions enabled. No random inputs. From a clean directory containing the scripts, manifest, audit, compressed cells and SHA256SUMS, run

```sh
python3 -B analyze.py > results.txt
python3 -B sensitivity.py > exploratory.txt
python3 -B figure.py
sha256sum -c SHA256SUMS
python3 -B review_check.py
```

To reconstruct aggregates instead, run the following first from a disposable copy. The download script writes a fresh manifest and uses an external cache for roughly 350 MB. Use a new empty cache for a fresh download. Check digests against the archive before trusting any regenerated files, since BTS may revise releases.

```sh
cache=$(mktemp -d)
python3 -B download.py "$cache"
grep '  manifest.csv$' SHA256SUMS | sha256sum -c -
python3 -B extract.py "$cache"
grep -E '  (cells.csv.gz|audit.csv)$' SHA256SUMS | sha256sum -c -
```

The archived gzip header uses zero timestamp and a stable file name. Compression libraries can affect byte identity. The initial analysis and figure were regenerated in a new directory from inputs alone and matched all output hashes. A repeat extraction from all twelve cached archives also matched the manifest, audit and compressed cells byte for byte. The reviewer used an independent fraction implementation. See [review notes](review.md).

## Files

- [Manifest](manifest.csv) lists monthly 2024 BTS PREZIP files accessed 2026-12-28 UTC. [Audit](audit.csv) gives mutually exclusive row counts from other_carriers through cancelled. The final two flags are auxiliary counts. [Cells](cells.csv.gz) contain per-carrier directed route, month and scheduled departure band totals. Bands 0–3 start every six local hours from midnight. The two minute columns sum positive arrival delays after capping at 180 or without capping. Late counts completed arrivals at least 15 minutes late.
- [Primary](primary.csv), [band](band.csv), [routes](routes.csv) give all matched comparisons. Pair order defines X minus Y. n counts cells, scheduled_x and scheduled_y sum included flights. panel_ok is the full pair eligibility flag. Individual routes use their own nine-month threshold. baseline is conditional on completion, intercept and slope define the cancellation-aware contrast as a function of a common penalty. cross is its zero. interior indicates a strict crossing inside 180 to 720. unc uses uncapped positive delay and fail uses late or canceled indicator losses. Each comparison has reversal and tie flags. Signs were decided before rounding.
- penalty_low and penalty_high are exact-endpoint equal-weight averages displayed to ten significant digits. weight_base and weight_loss endpoints use a fixed divisor n for sign tests. They bound weighted sums divided by n, **not** normalized weighted averages. penalty_robust and robust indicate uniform reversals over penalties alone or with weights. pass_route and pass_month count individual omissions maintaining both signs of an initial reversal. stable requires all. [Primary](primary_omit.csv) and [band](band_omit.csv) omission tables retain the original panel except the named group.
- [Exploratory route omissions](route_sensitivity.csv) record months whose deletion fails to preserve the original strictly opposite signs over the joint region. Only rows originally robust bear on loss of robustness. peak_month uses combined cancellation counts, selecting the first tied maximum. [Output](exploratory.txt) lists the five initially robust rows. These tests were added after inspecting the registered results.

[Separate 2025 validation](holdout/README.md) tests the five route examples and two carrier pairs on new records.
