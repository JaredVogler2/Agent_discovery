# How event dates control sensitivity to a travel-time change with drifting station clocks

*Technical note for review. Possible venues include Inverse Problems or a methods note in Geophysical Journal International, subject to a broader literature check and assessment of field relevance.*

## Abstract

In a sparse campaign with two first arrivals per event, station timing trends can absorb almost all of the signal of a propagation change. We analyze a chain of m stations plus a reference, 2m+1 equally spaced epochs, arbitrary event intercepts and station-specific affine timing biases. One source differs from the other repeated shots. Every assignment of epochs to events admits a unique identifying contrast. Yet the ratio of best to worst uniform error tolerance across permutations is asymptotic to **e m^m**. Explicit schedules attain both extremes to leading order. In a synthetic six-station chain a pair of simpler schedules changes the tolerance by a factor of 486. A tight drift prior restores separation in the weaker schedule. A layered example also shows why a detected time contrast need not identify the physical location of a velocity change.

## Background

[Double differences](https://doi.org/10.1785/0120000006) and [double-pair differences](https://doi.org/10.1093/gji/ggw397) have a long history in earthquake location. Time-lapse work uses [repeating events](https://doi.org/10.1093/gji/ggx057) to probe velocity changes. [Jiang et al.](https://doi.org/10.1785/0220190098) measured station timing errors from differences in airgun arrivals, observing both approximately linear drift and abrupt jumps. Those observations motivate this idealized question. With a fixed list of receiver pairs, can moving shots to different dates alone affect identifiability in bounded noise?

[Clock rigidity](https://arxiv.org/abs/2106.02199) gives a graph perspective on estimation in sensor networks. [Circuit imbalance](https://arxiv.org/abs/2108.03616) describes the spread of coefficients in minimal linear dependencies. Our question concerns the smallest normalized coefficient on a designated event as dates vary. We give a sharp asymptotic answer for one graph family. The contrast calculation uses elementary linear duality.

## Methods

At external campaign day t, model a pick at station j by an arbitrary event intercept, station term a_j+t b_j, travel time from the known source and an error bounded by ε. Set reference biases to zero by absorbing them in the event terms. This is a trend at a known epoch, ignoring within-event clock skew. Each hypothesis fits its own intercepts and trends. Source locations and medium predictions are specified. The two predictions may correspond to different slownesses in the same campaign design.

Stations 1 through m form a path with one shot on each link. The reference 0 shares one additional shot with each interior vertex and two with each end. All shots have the same source A except a probe at B on the first left pair (1,0). Assign the distinct integers 1 through 2m+1 as days. A within-shot difference cancels the event intercept. Shifts at A can be absorbed into station constants, leaving a single signal with amplitude P equal to the absolute change in the B-minus-A difference of station 1 relative to 0.

Let δ be the least possible maximum discrepancy in within-shot differences. With free trends δ=P L. Two error-contaminated hypotheses are separated exactly when δ>4ε. Each of the two picks can err under each of the two hypotheses, and free origins make that bound attainable. For a nonzero P this gives a critical error radius P L/4. A static station offset model gives L=1/2 for every assignment, and known station clocks give L=1.

Every nonreference vertex has three incident days. The signed coefficients of a contrast that removes intercept and trend must sum to zero locally and have zero first time moment. The ratio of two magnitudes equals the ratio of their respective distances from the third day in reverse order. Propagating these ratios gives a unique contrast w up to scale. Every coefficient is nonzero. Dropping one event destroys the contrast. Under free trends, L is exactly the probe magnitude divided by the sum of all coefficient magnitudes.

## Extremal result

With probe magnitude normalized to one, write S for the absolute sum. A coefficient reached in k steps is bounded by a product of k disjoint day differences because all denominators are at least one. The mean numerator distance cannot exceed 2m+1−k. Thus the two terminal coefficients contribute at most 2(m+1)^m and all preceding terms together contribute O((m+1)^m/m). In the [constructed schedule D](extension.md), consecutive-day pairs supply unit denominators, while the numerator distances are m+O(1) with mean m+1+O(1/m). This attains the terminal bound asymptotically. Reflecting station indices transfers a large terminal magnitude to the probe and gives S approaching its lower bound 2. Consequently

    max L / min L ∼ e m^m.

The [full proof](proof.md) treats both parities and gives exact witnesses. The sharper construction was registered after checking an initial factorial lower bound. At m=1024 the constructive and universal bounds on the ratio divided by m^m are 2.69722 and 2.72416, respectively.

Exhaustive small cases, with multiplicities counting all labeled schedules, confirm that the simple geometric pair F and R below misses the joint extrema.

| m | Schedules | Minimum L | Maximum L | Ties at each end |
|---:|---:|---:|---:|---:|
|2|120|1/23|3/7|4|
|3|5,040|1/157|15/34|4|
|4|362,880|1/1457|105/229|4|

## Synthetic first arrivals and drift controls

Assign left days 1 and 3, path days 2i on (i,i+1), interior reference days 2i+1 at i and right days 2m and 2m+1. This is schedule F. In R reflect station indices when assigning days while leaving B at the left. Reversing calendar time alone would leave all sensitivities unchanged. We get L_F=1/(5·3^(m−1)−1) and L_R/L_F=2·3^(m−1).

In km use surface coordinates 0 at the reference and 30+4(i−1) at station i, with A at −30 and B at 12. A direct speed of 5 km/s gives differences 6 and 1.2 s, hence P=48 ms for a 1% slowness increase. With m=6 the critical pick radius increases from 0.00988 ms under F to 4.804 ms under R. Thus 1 ms errors permit confounding under F and separate the hypotheses under R.

For a lower layer of speed 6.25 km/s beginning at 3.5 km depth, the head-wave intercept is 0.84 s. Direct and refracted times cross at 21 km. The A distances of 30 and 60 km use the head wave and both B distances of 12 and 18 km use direct arrivals. The A difference becomes 4.8 s. A 1% increase in all slownesses now gives P=36 ms. The same change in the four-ray contrast arises from a 0.75% increase in deeper slowness alone, since the new intercept cancels and these branches persist. The two physical alternatives are observationally identical after adjustment of offsets. With B=A all changes are likewise hidden.

![Direct-arrival separation and extremal bounds](schedule.png)

**Figure 1.** A. Direct-arrival discrepancies under free slopes and under a 1 ms/day cap for F. Values above 4 ms separate the predictions for a 1 ms per-pick bound. B. Constructive and universal bounds at evaluated sizes, joined to guide the eye. The lower curve alternates by parity through 32, followed by powers of two.

At m=2 through 16 and for both media, F fails and R succeeds under free drift. A relative cap of 1 ms/day per hypothesis restores F separation in every case. A cap of 100 ms/day reproduces free-drift values for all three initial schedules F, R and the [zigzag control Z](protocol.md). At 1 ms/day Z separates in only 15 of 30 cases. These are deterministic cases with shared geometry. They carry no sampling interpretation.

The cap study covered 450 combinations. Exact rational bounds agreed in 444. The largest positive interval width was below 2×10⁻¹³ ms. Five intervals touched the 4 ms decision threshold. Post hoc exact primal reconstruction closed all six intervals, including all five at exactly 4 ms. Those five permit overlap. An [independent check](review.md) reproduced unrestricted results by predicting an omitted difference through nested affine extrapolation.

## Interpretation and limitations

A schedule can preserve full rank while leaving almost no margin for error. For this graph and signal, a designer can score dates using a single propagated contrast. Any realistic recommendation would require empirical bounds on clock behavior and source repeatability. Independent timing calibration may largely remove the sensitivity. The example allows unlimited offsets and uses sparse prescribed picks with unfavorable schedules. It excludes cycle slips, evolving source locations, changing phase associations, in-event skew and arbitrary path variation. Natural earthquakes generally lack controlled dates and exactly known geometry. The result concerns the specified campaign model. Its relevance to denser arrays and realistic observation schedules remains open.

[Search record and references](sources.md) · [Reproduction](README.md)
