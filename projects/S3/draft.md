# Widening a translating front can reverse the apparent lag of an exactly centered average

*Methods note for consideration in Limnology and Oceanography: Methods. AI research draft, pending novelty and domain review.*

## Abstract

A point sensor and a spatial average can disagree on front arrival even when the average includes the point and has exactly the same centroid. For a translating Gaussian-smoothed step, 134 of 2,489 centered 17-column binary masks yielded opposite derivative cross-correlation lags at two of six tested widths with at least 0.5% separation from the next integer lag. The strongest case shifted from −7 to +6 pixel transit times. Exact interval bounds exclude every continuous optimum of the wrong sign at both widths. When synthetic signals were averaged over 89 eligible MODIS-Aqua availability masks from two sites, four masks yielded discrete reversals. None of those four were exactly centered. Only availability was observed. The test concerns timing estimators under fixed support.

## Why support matters

[Pathfinder averaging](https://doi.org/10.1029/98jc00455), [in situ temperature uncertainty](https://doi.org/10.1002/2013rg000434), and [scale mismatch in wind observations](https://doi.org/10.22541/essoar.176469127.71657349/v1) motivate checking geometry before interpreting lag as a sensor delay. A simple support displacement cannot explain a sign change with width if the response centroid defines timing. A peak estimator behaves differently. [Mode trees](https://doi.org/10.1080/10618600.1993.10474599) and [continuation methods](https://doi.org/10.1007/s10898-011-9833-8) already address the behavior of density modes under smoothing. Our contribution is a constrained counterexample with a finite census and a separate test using ocean imagery masks. [Search record](sources.md).

## Model and registered tests

A front travels east at one pixel per time unit. Its signal in column j is Φ((t−j)/s), where Φ is the standard normal CDF. The point is column zero. Weight each derivative by fixed normalized nonnegative weights pⱼ to obtain the blend derivative. Correlate the point derivative at t with the blend derivative at t+k over the entire real line. Completing the square gives a common factor 1/(2s√π) times

    C(k) = Σⱼ pⱼ z^((k−j)²),    z = exp(−1/(4s²)).

Negative k indicates that the blend leads. This choice avoids correlating nonstationary levels. The derivative centroid is Σⱼ j pⱼ regardless of s. Reversing motion reflects C. Mirror symmetry forces tied opposite peaks or a zero lag, whereas equal centroids impose only one linear constraint.

We [registered](protocol.md) six z values (1/2, 3/4, 4/5, 9/10, 19/20, 39/40). For each, score integer lags −8 through 8. A reversal requires two nonzero opposite winners, each separated from second place by at least 0.5% of its winning score. For z=a/b, multiply by total count and b²⁵⁶ to compare integer sums. All pairs are included in one mask-level indicator. We selected the pair with greatest smaller relative margin, breaking ties by mask integer then width order. The optimized margin describes an extreme. No probability model or multiple single-pair significance tests enter the census.

## Findings

| Mask restrictions, ≥5 occupied columns | Eligible | Unique reversal | ≥0.5% | ≥1% |
|---|---:|---:|---:|---:|
| Center occupied, zero first moment | 2,489 | 230 | 134 | 62 |
| Mirror-symmetric subset of first row | 247 | 0 | 0 | 0 |
| Zero first moment alone | 4,898 | 604 | 368 | 196 |
| Center occupied alone | 64,839 | 6,424 | 3,184 | 1,034 |
| All | 127,858 | 12,448 | 6,254 | 2,458 |

Mask 110887 occupies −8, −7, −6, −3, 0, 4, 5, 7 and 8. The three consecutive western columns produce a sharp local peak. Widening the kernel gives the four eastern columns more collective influence. At s≈0.601 and 1.540, the integer winners are −7 and +6 with 21.78% and 3.78% margins. Across all six widths the winners are −7, −7, −7, +6, +5 and +4. The last two margins fall below 0.5%.

![Support and kernel score curves for two widths, showing peak lag moving from west to east](front.png)

**Continuous verification.** The score decreases outward beyond the support. Divide the half on the unwanted side of zero, including zero, into intervals of length 1/512. On each, sum the component scores at their respective nearest points to their centers, obtaining an upper bound even when the individual maxima occur at different lags. Compare with a single witness on the desired half.

| z | Witness k | Lower bound there | Upper bound on opposite half |
|---|---:|---:|---:|
| 1/2 | −7 | 0.22222 | 0.18857 |
| 9/10 | 5.90625 | 0.34847 | 0.33618 |

After the registered numerical check we [certified](certificate.py) these outward-rounded bounds with integer arithmetic. Distances are multiples of 1/512. Split the squared distance into an integer and a binary fraction. Bound powers for successive fractional bits by repeated square roots, rounding outward on a grid of spacing 10⁻²⁴ after each root and multiplication. Positive factors preserve the bounds. Every global optimum has the indicated sign. This does not require uniqueness. Even if normalized weights change with total absolute difference below 0.01229, both signs survive because any pairwise score contrast changes by at most that difference, the component contrasts lying in [−1,1].

## Stress test using measured availability

We used [NOAA CoastWatch MODIS-Aqua daily R2019.0 SST masks](https://coastwatch.pfeg.noaa.gov/erddap/griddap/erdMH1sstd1dayR20190.das), 9×17 windows near 35.979°N 71.979°W and 33.979°N 139.979°W. Sampling every seventh available archive index yielded 50 dates per site in 2020 and 53 in 2021. We retained only finite indicators and counted available pixels by column. Signals are identical across rows. A snapshot is frozen throughout simulated passage. Requiring ≥17 finite pixels in ≥5 columns excluded 117 of 206 snapshots.

| Site and year | Eligible | Unique reversal | ≥0.5% | ≥1% |
|---|---:|---:|---:|---:|
| Atlantic 2020 | 16 | 2 | 1 | 0 |
| Atlantic 2021 | 20 | 0 | 0 | 0 |
| Pacific 2020 | 27 | 2 | 2 | 2 |
| Pacific 2021 | 26 | 2 | 1 | 1 |

Both years met the pooled secondary prediction. Qualifying dates were 31 October 2020 in the Atlantic and 21 November 2020, 5 December 2020 and 9 July 2021 in the Pacific. Only one reversal survived requiring the exact center pixel (1/49). Among the seven masks with zero longitudinal first moment there were none. Thus the observations do not replicate the exact balancing constraint. An [independent enumeration](independent.py) using combinations reproduced the primary counts, best mask and four dates [before comparison](independent.txt).

## Scope

The synthetic example shows why checking the centroid alone can miss an apparent reversal. For candidate timing comparisons, a useful diagnostic is to compute both the derivative centroid and peak lag over plausible widths with the actual support. A moving cloud mask, variable velocity, nonuniform pixel footprints, front orientation, intermittent sampling and real sensor physics could all change these results. Missingness need not be caused by clouds. Dates may be dependent and sites were selected, so these counts cannot establish prevalence. No buoy measurements, temperature changes or actual product lags were analyzed. A field test would need independently timed point observations, documented product inputs and time-varying weights.
