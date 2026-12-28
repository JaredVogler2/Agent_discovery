# A field stress test of soil temperature timing checks under wet conditions

Research draft, 28 December 2026. Authorship and priority remain open.

## Abstract

Physical diffusion delays and attenuates soil temperature oscillations. A relative clock offset also delays a wave but leaves its amplitude unchanged in an ideal periodic record. We tested whether that distinction helps recover inserted shifts in hourly U.S. Climate Reference Network records. After calibration on dry weeks in 2021–22, a two-frequency joint model reduced station-weighted mean absolute error from 0.852 to 0.525 hours relative to a phase-only comparator on 91 wet weeks at eight stations in 2023–24. Its classification accuracy was 68.9%, below the registered 80% criterion. The unshifted records received a false alarm in 47.4% of cases by station weighting. When we subtracted each unaltered estimate to isolate recovery of the injected change, the joint model had greater error at every station. A separate 2025 evaluation reproduced this contrast across a smaller panel. The experiment tests a specific timing check and does not determine whether any field clock was faulty.

## 1. Question

In a homogeneous half-space with thermal diffusivity κ and a periodic boundary, the one-dimensional heat equation has a decaying harmonic solution. At angular frequency hω, advancing depth by Δz multiplies the complex wave coefficient by exp[−(1+i)Δz√(hω/(2κ))]. Thus log amplitude loss and phase lag are equal in radians. Two-depth and multiharmonic analysis have a substantial history [1–3]. Beardsmore and colleagues already used amplitude decay and phase at multiple frequencies to estimate diffusivity [3]. In streambed heat tracing, jointly estimating quantities from weakly resolved amplitude and phase can yield erratic results [4].

Here we compare recovery of controlled timing changes in actual seasonal records. A delay s adds hωs to phase lag. The aim is to remove propagation changes shared by amplitude and phase without losing sensitivity to that delay. Rain-associated moisture changes offer a natural challenge to a stationary conduction model. They do not provide randomized changes in diffusivity.

## 2. Field records and methods

The [protocol](protocol.md) was committed at 24bd942 before reading hourly observations. We used NOAA NCEI USCRN hourly02 records [5] from Muleshoe, Stillwater, Manhattan, Lincoln, Des Moines, Chillicothe, Champaign and Batesville, one site per state in a central U.S. transect. NOAA reports hourly soil values from multiple colocated sensors. We assigned hour-ending timestamps to the preceding local standard hour. Each year contributed 21 successive seven-day windows from May 1. All 32 station-year files were retrieved. The [manifest](manifest.csv) fixes station names, data URLs and checksums.

Each analysis required complete rain, 5 cm moisture and the two soil temperatures for the week, plus a preceding day of moisture and one hour of temperature on either side. Accepted values lay in [0,500] mm hourly precipitation, [0,1] volumetric moisture fraction and [−40,70] °C. The primary comparison used 5 and 10 cm depths. The deeper sensitivity used 10 and 20 cm. A dry week received at most 1 mm. A wet week received at least 12 mm and its maximum daily mean 5 cm moisture exceeded the preceding day's mean by at least 0.025. We retained the remaining ≥12 mm weeks as a separate comparison.

For each series we fit an intercept, centered linear trend and sine and cosine pairs at one and two cycles per day by least squares. With complex coefficients cosine minus i times sine we used log amplitude ratios A and phases P of the shallow coefficient times the conjugate of the deep coefficient. Both depths needed daily amplitudes ≥0.20 °C and semidiurnal amplitudes ≥0.05 °C. We selected weeks on the original series, then delayed the deeper trace by s=−1, 0 and +1 hours using observations at t−s, including actual neighboring hours. We kept the unaltered shallow series. This is an artificial change to one depth, not a change to the common time base.

At each station we centered the four features (A₁,A₂,P₁,P₂) by their coordinatewise medians over at least four eligible dry calibration weeks in 2021–22 and wrapped phase differences into [−π,π). We fit the centered vector by unweighted least squares to

    b(1, √2, 1, √2) + sω(0, 0, 1, 2),     ω = 2π/24 per hour.

The coefficient b absorbs the hypothesized common change in diffusion. The phase-only comparator fixes b=0. The three additional checks use centered daily phase divided by ω, daily phase minus daily log attenuation divided by ω, and (P₂−√2P₁)/((2−√2)ω). We verified joint recovery on synthetic noiseless harmonics over three diffusion changes crossed with three time shifts. Maximum absolute timing error was below 3×10⁻¹⁵ hours.

The principal target is the signed shift imposed relative to the archived records. Any naturally occurring phase anomaly remains in the error. The paired target instead subtracts the estimate from the unaltered week before scoring each nonzero shift. It measures the response to inserting a known change, with an extra matched reference unavailable in routine fault screening. Each station contributes its mean over weeks and shift conditions. We average stations equally, requiring four or more eligible test weeks in the relevant stratum per station. We classify estimates below −0.5 as early and above +0.5 as late, with the intervening values classified unchanged.

## 3. Held-out results

Of 336 calibration windows, 75 supplied dry references. All eight stations qualified. Of 336 test windows at 5–10 cm, 44 failed completeness or range checks and 23 failed the amplitude criteria. Of the 269 remaining windows, 91 met the wet definition, 70 were dry, 39 had sufficient rain without the specified moisture response and 69 fell outside those classes. The primary wet sample retained all eight stations and represents 273 unaltered or shifted evaluations. The three versions of a week share almost all measurements.

|Estimator|Absolute error, h|Correct class|False alarms at zero|Largest error, h|Paired error, h|
|---|---:|---:|---:|---:|---:|
|Joint|0.525|68.9%|47.4%|1.935|0.113|
|Phase only|0.852|61.4%|56.9%|2.355|0.064|
|Daily phase|0.948|60.1%|59.4%|2.923|0.043|
|Daily phase minus attenuation|0.434|73.3%|40.4%|1.740|0.058|
|Two phases differenced|1.348|51.9%|66.6%|7.010|0.414|

The first registered prediction held. The joint model improved average absolute error by 0.327 h (19.6 min) against the specified phase comparator. Leaving out each station in turn gave differences from −0.389 to −0.243 h. The joint model nevertheless had greater absolute error at Muleshoe, Lincoln and Champaign. Its classification accuracy fell 11.1 percentage points short of the second criterion. The simpler daily phase minus attenuation method had the lowest primary error in this panel.

![Station-wise primary and paired errors](figure.svg)

**Figure 1.** Mean absolute errors by station on wet weeks in 2023–24. The axes differ between panels. After removing each unaltered estimate the phase comparator outperformed the joint fit at every site. Weeks are the units of weather exposure. The three shifts are related perturbations.

**Controls.** The joint model also had lower primary-style error at 5–10 cm in dry weeks (0.515 versus 0.787 h) and in the six-station, 37-week rainy comparison without a sufficient moisture rise (0.593 versus 0.953 h). Thus its apparent gain is not specific to the wet definition. Requiring semidiurnal amplitude ≥0.10 °C and recalibrating left seven stations and 78 wet weeks, with joint error 0.503 h and 73.3% accuracy. At 10–20 cm, 73 wet weeks across six sites yielded 0.477 h and 79.1%. For this deeper pair the joint model lost to phase only in the dry and rainy-without-rise strata at the original cutoff. A stricter deeper subset reached 88.6% accuracy but retained just four sites and 42 wet weeks. These checks change sample composition and do not rescue the failed primary classification prediction. The [full results](summary.csv) and [independent implementation](review.md) agree.

## 4. Separate 2025 evaluation

After viewing the original results, the lead registered a [follow-up](holdout/plan.md) at e21f227 with the original dry calibration and later records. Only four sites met the wet-week requirement, with 30 weeks total. The prediction that daily phase minus attenuation would beat the joint model failed. The simpler method had lower error at three sites but much larger error at Batesville (1.251 versus 0.513 h), yielding aggregate means of 0.582 and 0.497 h. Omitting Batesville changed the simple-minus-joint contrast from +0.085 to −0.132 h.

The joint model again beat phase alone on the first target (0.497 versus 0.606 h) and lost on the paired target (0.141 versus 0.081 h). Its classification accuracy was 70.1% and its zero-shift false alarm rate 44.8%. This [additional comparison](holdout/README.md) is a test on a later year with different coverage. It cannot separate changes in year from changes in the contributing stations.

## 5. Interpretation and limits

Removing a shared attenuation and lag component can reduce baseline error while adding variability to the response to a true perturbation. The two errors answer different questions. Over a finite seven-day window a one-hour shift also replaces a boundary hour and changes fitted amplitudes under weather transients. The paired result is compatible with this mechanism, but does not establish it. The joint calculation weights log ratios and phase radians equally and does not account for heteroscedasticity or correlated errors. Dry medians can absorb stable depth and timing differences. Weather, variable depth profiles, amplitude selection, sensor response, changes in the contributing probes and nonconductive heat transport can all violate the assumed relationship.

All reported percentages summarize the selected station panel. Neither the stations nor the overlapping perturbations are independent random draws. The station omission ranges describe sensitivity, without inferential confidence coverage. The sizeable unaltered alarm rates argue against use as a stand-alone field fault detector. No clock was independently verified. A stronger validation would pair separately logged, synchronized probes with a reference clock, cross sensor depths and impose blind offsets while retaining calibration and maintenance history.

## References and status

1. I. N. Nassar and R. Horton. [Computing mean apparent soil thermal diffusivity from daily observations of soil temperature at two depths](https://doi.org/10.1097/00010694-198504000-00002).
2. N. Persaud and A. C. Chang. [Determination of soil apparent thermal diffusivity from multiharmonic temperature analysis for nonuniform soils](https://doi.org/10.1097/00010694-199003000-00001).
3. G. Beardsmore, S. Egan and M. Sandiford. [A Fourier spectral method to measure the thermal diffusivity of soil](https://doi.org/10.1520/GTJ20180300).
4. D. Irvine et al. [Improved vertical streambed flux estimation using multiple diurnal temperature methods in series](https://doi.org/10.1111/gwat.12436).
5. NOAA National Centers for Environmental Information. [USCRN hourly observations and documentation](https://www.ncei.noaa.gov/pub/data/uscrn/products/hourly02/), accessed 28 December 2026 UTC.

See the [search record](sources.md) and [reproduction instructions](README.md). A negative methods note could fit *Environmental Monitoring and Assessment* or *Geoscientific Instrumentation, Methods and Data Systems*, subject to priority review and stronger validation. No journal submission or patent action has occurred.
