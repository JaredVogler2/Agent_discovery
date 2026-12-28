# U2 • Diary starts and calendar bias

**The two-window prediction failed.** The 2006–11 holdout supplied no eligible chains. The first-week difference clears the modeled calendar and sampling allowance in development and a separate earlier comparison. Both margins disappear under a doubled variance proxy. [Manuscript](manuscript.md) · [Prior art and data](sources.md) · [Independent review](review.md)

Sequence of checks

1. [Protocol](protocol.md) e35a101. Development [file log](dev-log.txt), [date audit](date_qa.txt), [analysis](dev-results.csv).
2. [Freeze](freeze.md) and [early comparison plan](early-plan.md) 35f7806. [Holdout](hold-results.txt) before [earlier analysis](early-results.csv).
3. [Spacing plan](spacing-plan.md) 6031c96. Both post-break seven-day strata fail the below-10% prediction. [Fixed-weight sensitivity](sensitivity.txt).

## Reproduction

Use CPython 3.12.14 from this directory. Core analysis requires only the standard library, with no random draws. [Pinned plotting packages](requirements.txt) are needed for the figure. All files except the plots should be independent of OS fonts. For an isolated run copy the Python files to an empty directory first. Compare generated manifests against those here before interpreting changes.

~~~sh
set -e
for era in dev hold early; do
  python3 -B extract.py "$era" > "$era-log.txt"
  if [ "$era" = dev ]; then python3 -B date_qa.py > date_qa.txt; fi
  python3 -B analyze.py "$era" > "$era-results.txt"
  if [ "$era" != hold ]; then
    python3 -B independent.py "$era" > "independent-$era.txt"
  fi
done
python3 -B sensitivity.py > sensitivity.txt
python3 -B figure.py
~~~

The first two Python programs that retrieve data, extract.py and date_qa.py, require network access to public BLS archives. For offline aggregate analysis omit those two calls and keep the archived chain, unit and spacing tables. The independent calculation uses chains only. No optimizer output or independent score exists for hold. Each extraction now runs [spacing.py](spacing.py) on the same in-memory input, a later diagnostic separate from primary selection. The 14 ZIP downloads are processed in memory, one annual file at a time per era. Date audit independently refetches five files. Scripts produce no record-level files. Keep logs, results and any extensions aggregate. Check small cells and possible differencing again before changing the sample or source vintages.

* Manifests give year, public URL and SHA-256. Logs list FMLD partitions, paired exclusions and absent EXPD flags. The units file uses pooled individual means and the exact calendar allowance for those weights.
* Chain rows give length, pairs, variance factor b and six normalized averages of date means. Rows sort by decreasing length then increasing b, with ties in chronological order. Weights index those rows from zero. Results give the mean, calendar allowance, one-sided radius, sum, lower limit and two variance sensitivities.
* Spacing tables show both, one or neither week with expenditure rows. Zero, eight and remainder, when shown, partition other. Post-break seven-day tables suppress detailed shares to prevent subtraction using released week margins. Pre-2004 other spacing has zero observations.
* U.S. Department of Labor, Bureau of Labor Statistics, Consumer Expenditure Survey, Diary Survey, 1998–2011. Public use data credited as specified in [documentation](sources.md). All estimates and interpretations here are independent of BLS.
