# Does a low fireball speed at maximum light imply a slow atmospheric entry?

*Catalog note for review. A possible venue is Research Notes of the AAS. No submission or authorship decision.*

## Abstract

A fireball can be below local escape speed at peak brightness even if its fitted no-atmosphere speed was above escape for every possible bearing. Three of 822 paired European Fireball Network records met that criterion after allowing for Earth rotation, displayed precision and the reported initial speed error. We had predicted at least five. All three peaks were higher than the last measured velocity point on descending trajectories. Allowing another 0.5 km/s of peak error left just one reversal. Separately, among 244 NASA/JPL CNEOS vectors in 2015–25, three had norms below 11.2 km/s. Under a peak interpretation, rotation and rounding left one strictly below escape, one strictly above and one ambiguous. The strict negative had only about 0.021 km/s of margin at the most favorable endpoint. This evidence does not identify a previously Earth-bound object.

## Question and data

[Clark et al. (2016)](https://arxiv.org/abs/1602.03123) examined two unusually slow US Government events from 2008 and 2014 and modeled atmospheric effects in evaluating temporary capture. [CNEOS documentation](https://cneos.jpl.nasa.gov/fireballs/intro.html) associates velocity with peak brightness while also calling the components pre-impact. The [API](https://ssd-api.jpl.nasa.gov/doc/fireball.html) calls them entry velocities. The epoch cannot be inferred securely from those labels. [Duran and Loeb](https://arxiv.org/abs/2609.06745) already quantified the difference between initial and peak speeds for 822 European fireballs in calibrating solar hyperbolicity assessments. We instead test whether the sign relative to local **Earth** escape can reverse even allowing the most favorable bearings for each stage.

We registered the [design](protocol.md) before accessing the two event tables. The older CNEOS cases and aggregate EFN deceleration statistics were known. The [JPL extract](jpl.csv) ends in December 2025. Of 1,050 events, 349 report velocity components and 346 also have complete geometry. From 2015 on, 244 of 405 have vectors and 243 have complete geometry. We make no speed assignment to the 701 records without vectors. Five complete records have nominally outward radial velocity and remain in the audit. Earlier work already describes [sign problems](https://doi.org/10.5281/zenodo.25706820).

The [EFN catalog](https://doi.org/10.26093/cds/vizier.36670157) has 824 fireballs in 2017–18. Of those, 822 have usable pairs. According to [Borovička et al. (2022)](https://arxiv.org/abs/2209.11186), Vinf estimates the speed at the luminous beginning after removing atmospheric drag. The label does not refer to speed infinitely far from Earth. Vmax and Vter are fitted speeds at maximum brightness and the final velocity measurement. The latter can precede the luminous endpoint. The three estimates share modeling assumptions and data. EFN samples a different body-size and detection regime than CNEOS.

## Calculation

For rotating-frame velocity v and geocentric position r, the speed margin is

    m = |v + ω × r| − sqrt(2 μ / |r|).

This has the sign of the local two-body specific energy. A filtered count below 11.2 km/s ignores direction, altitude and rotation. We use WGS84 ellipsoid geometry and a point-mass potential. This local diagnostic omits higher gravity moments, lunar and solar forces, and any integrations through the atmosphere.

For geodetic latitude φ, height h and longitude λ, write t=sin²φ, e² for squared eccentricity, a for equatorial radius and N=a/sqrt(1−e²t). Then distance to the spin axis is ρ=(N+h) cos φ and the rotational velocity is ωρ(−sin λ,cos λ,0). The squared radius is

    a²(1−e²(2−e²)t)/(1−e²t) + 2ah sqrt(1−e²t) + h².

Both ρ and radius decrease with absolute latitude and increase with h over the studied altitudes, by differentiation. Thus endpoint latitudes in absolute value and endpoint heights bound both. For a component box we take interval sine and cosine extrema, propagate each velocity component and bound its norm by minimum and maximum distances to zero. Combining speed extremes with radius extremes gives a conservative enclosure. When the bearing is unavailable, a scalar speed interval [l,u] gives the inertial speed enclosure [max(0,l−ωρ_max), u+ωρ_max] by the triangle inequality. This also allows no rotational adjustment. Margins within 10⁻⁸ km/s of zero do not receive a strict sign.

JPL boxes use ±0.05 km/s per component, ±0.05° in coordinates and ±0.20 km in height including a 0.15 km geoid allowance. Missing altitudes span 0–150 km. The primary box is a common precision scenario. Some fields have more or fewer printed decimals. An exploratory check using literal half-last-digit widths gave the same sign counts. In EFN we use half the displayed unit, add one tabulated initial speed error and allow any bearing independently at both stages. This deliberately avoids relying on approximate radiant directions. These deterministic allowances are not confidence intervals.

## Findings

![Local escape margins under CNEOS rounding and EFN stage changes](margins.png)

*Figure 1. Upper intervals use reported JPL components. The lower endpoints shown for EFN are conservative across every possible bearing. The lower panel connects each initial lower bound to the same event's peak upper bound. No event is linked across catalogs.*

Of the three post-2014 vector norms below 11.2 km/s, the following intervals result.

| UTC | Speed margin, km/s | Interpretation under the primary box |
|---|---:|---|
| 2018-04-19 13:39:39 | −0.17273 to −0.02051 | Strictly below |
| 2018-09-20 18:29:03 | −0.09006 to +0.21424 | Both signs possible, altitude missing |
| 2020-08-02 16:36:24 | +0.03958 to +0.18543 | Strictly above after rotation |

The registered one-case prediction held. For the April event the favorable outer bound is −0.0205106 km/s and a realized box corner reaches −0.0205912. The smallest speed increase that could reach escape over the entire box therefore lies between 20.51 and 20.60 m/s. That is small compared with reported CNEOS uncertainties ([Peña-Asensio et al.](https://arxiv.org/abs/2508.01454), [Duran and Loeb](https://arxiv.org/abs/2609.06745)). Neither an added ±0.5 km/s speed allowance nor the alternative unknown-direction 85–150 km entry scenario leaves a strict negative in 2015–25.

Over all 349 vectors the primary calculation gives 343 positive, two negative and four ambiguous signs. All four ambiguous cases admit actual corners of both signs. With independent event boxes this makes the total range of two to six negatives attainable. The historical July 2008 event survives a +1 km/s increase, while the June 2014 event is ambiguous. An imposed increment is a sensitivity test only. The code does not infer a physical history from a scalar change.

### Paired European events

| EFN identifier | Initial margin floor, km/s | Peak margin ceiling, km/s |
|---|---:|---:|
| EN081017_183306 | 1.5935 | −1.2133 |
| EN270918_215123 | 3.0791 | −0.0871 |
| EN081018_195513 | 2.5358 | −0.4021 |

Every paired initial estimate was strictly above escape under the allowances. At peak, 814 were strictly above, five unresolved and three strictly below. The prediction of at least five strict reversals failed. The predicted majority held (three of three), a weak result given the small denominator and uniformly positive initial signs. One reversal was in 2017 and two in 2018. Tripling the initial error left all three. Widening the peak allowance by 0.5 km/s retained only EN081017_183306. The same one survived a favorable +1 km/s, and none survived +2 or +4 km/s. The [sensitivity table](stage.csv) includes the no-rotation control.

A [registered follow-up](terminal-plan.md) checked whether each low peak could be a fit extrapolated below the final measured velocity height. All three had a peak above that height after rounding, with radiant zenith distances below 75°. Under a descending track this excludes extrapolation past that endpoint. It cannot establish coverage at the early end or validate the fitted speed. Across 822 pairs with terminal measurements, 89 had strictly negative terminal energy allowing any latitude and direction. Of these, 82 had a strictly positive peak, four an ambiguous peak and three a negative peak. All three selected cases retained a negative terminal sign under the additional 0.5 km/s stress. Both follow-up predictions held. The [independent checks](review.md) reproduced the primary counts and the three terminal comparisons.

## Limits

Reported precision excludes very little of the possible sensor error. The April 2018 margin does not survive modest uncertainty beyond display resolution. Atmospheric drag, fragmentation, retrieval error, velocity definition and selection can all affect the comparison. The three EFN pairs are counterexamples to using the modeled peak sign as a proxy for the modeled initial sign. Their shared velocity fits cannot establish the cause of a particular JPL report. A temporary capture assessment would need independent trajectory observations, calibrated uncertainties, a deceleration model and orbital back-integration.

[Source log](sources.md) · [Reproduction](README.md)
