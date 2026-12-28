# The longest mean wait at a shared stop can occur without full synchronization

Draft technical note for review. A possible venue is *Public Transport*. Authorship remains open.

## Abstract

For passengers taking the first available vehicle, what is the worst mean wait consistent with the frequencies of several regular lines? We prove that any maximizing timetable has a connected graph of coincident departures. For three lines this reduces continuous optimization to a finite list with length equal to the sum of three pairwise period gcds minus two on a reduced integer grid. A common departure maximizes the wait for two lines. In an exhaustive grid it failed for 373 of 1,330 three-line count multisets. At frequencies of 2, 3 and 5 trips per hour, separating a triple coincidence into two pairwise coincidences increases the mean by 24 seconds. We derive exact formulas for two families. We also find that a fixed total of 36 trips and three reported five-minute headways can conceal a difference exceeding one minute between the compatible worst-case means. The comparison assumes exactly periodic services and uniform arrivals.

## Background and scope

A rider who accepts any line on a common corridor experiences the merged departure process. Transit research has long studied line choice, wait distributions and timetable coordination [1–4]. The event sequences themselves have a mathematical history in periodic superposition and pooled intervals [5,6]. Here we fix the route choices and exact trip counts. We allow each line to have its own unknown but constant offset, and ask which offsets maximize waiting. We also examine the information lost when line headways are reported to the nearest minute.

The seemingly unfavorable arrangement is a common departure of all lines. Such a coincidence preserves long gaps between successive departures of a pair. We predicted it would remain extremal for triples. This prediction failed. The failures come from how a third line changes individual gaps, even in the absence of congestion, demand spikes or movement along a route [7].

## Model

Over one repeating hour, let each line i make nᵢ equally spaced trips with period 60/nᵢ minutes. A rider arriving uniformly over the hour takes the next departure of any line. Each departure has sufficient capacity. Simultaneous trips count separately and contribute zero gaps. Using circular gaps d in minutes, the mean wait W is Σd²/120. A gap d contains fraction d/60 of arrivals and their conditional mean wait is d/2.

We benchmark against equally spaced combined trips, yielding 30/N minutes for N=Σnᵢ, and against taking the fastest line alone, yielding 30/max nᵢ. The first is a universal lower bound and may be unattainable with the fixed periods. We also evaluate alignment with every offset zero and independent random phases. For the latter, the probability of no departure during x minutes is Πᵢ max(0,1−xnᵢ/60). Integrating this polynomial up to the shortest period gives the mean across independently phased timetables. It need not describe any particular timetable.

## Exact maximization

**Theorem 1.** Join two lines if they have any simultaneous departure. A timetable maximizing W has a connected graph. Set L=lcm(nᵢ) and hᵢ=L/nᵢ. After rotation, every maximizing schedule has integer phase offsets in ticks of 60/L minutes.

To see this, rotate one disconnected component by a sufficiently small signed amount. All coincidences persist and the order of departures is unchanged. The circular gaps adjacent to other components change linearly with nonzero slope. Their squared sum is strictly convex, so the unshifted point cannot be a maximum. In a connected graph each tie fixes a phase difference to an integer number of ticks. Following a spanning tree proves the assertion. A maximum exists by continuity and compactness of the phase circles.

For two lines connectivity is equivalent to alignment after rotation. For three, define gᵢⱼ=gcd(hᵢ,hⱼ). The three pairwise phase differences modulo these respective gcds determine the rotation class. Every combination occurs by the congruence criterion, since the three gcds are pairwise coprime on this reduced grid. At least two residues must vanish for connectivity. There are therefore **g₁₂+g₁₃+g₂₃−2** candidate classes, compared with g₁₂g₁₃g₂₃ without the connectivity test. The [proof](proof.md) gives the full construction.

### Two exact families

**Theorem 2.** For counts (2,b,c) with 2≤b≤c, the worst wait equals the aligned wait if b or c is even. Otherwise the gain above alignment is

    15 (1 − gcd(b,c)/b) / c² minutes.

An even line can absorb both departures of the first line at alignment. For odd counts put x=b/gcd(b,c). The aligned two faster lines lose 2x² squared ticks when the slow line is added at alignment. There is a phase choice costing only 2x. The slow line meets the fastest at zero, while its other departure falls one tick after a departure of the middle line. The [case analysis](proof.md) proves this is optimal even if the two faster lines never meet. The formula is strictly positive when b does not divide c and both are odd.

**Theorem 3.** For pairwise coprime counts 2≤a<b<c and c≥ab, define M as the largest value of min(x,y)(1−max(x,y)) over x=i/a and y=j/b for integers 0≤i<a and 0≤j<b. The gain is 60M/c² minutes. Its upper bound 15/c² is asymptotically sharp in the scaled coefficient.

The [separate proof](sparse.md) measures time in fast-line periods. Two slower departures within the same fast gap offset part of each other's reduction in squared gaps. Their interaction term is exactly the kernel defining M. Slow-pair differences are separated by c/(ab)≥1, limiting the possible interactions. The proof bounds two-interaction cases and the cost of moving a line off its fractional grid. It constructs an optimal schedule by placing both maximizing fractions within the first fast interval.

These formulas were developed after observing the primary grid. They do not validate the initial triple prediction. In their overlap with a=2, the maximal kernel is (b−1)/(4b), giving the same gain.

## Exhaustive tests

The [registered grid](protocol.md) comprises all unordered count multisets, with repetition, from 2 through 20 for two or three lines and 2 through 10 for four. We enumerated every labeled integer offset class up to rotation, preserving permutations as distinct schedules within one input. We calculated the circular squared-gap sum and checked the maximizing witness by counting empty whole ticks after each possible arrival tick, adding half a tick for the fractional wait. Exact integer and rational arithmetic were used throughout.

| Lines | Count multisets | Rotation classes | Strictly above alignment | Largest gain |
|---|---:|---:|---:|---:|
| 2 | 190 | 190 | 0 | 0 s |
| 3 | 1,330 | 489,114 | 373 | 24 s |
| 4 | 495 | 16,631,419 | 94 | 24 s |

Direct labeled enumeration on integer and half-tick grids for pairs and triples through seven trips checked 934,623 schedules. An [independent implementation](review.md) reproduced all 2,015 primary maxima and aligned values. A development error in that implementation failed a physical upper bound. Correcting its handling of the next departure after a tie resolved the disagreement.

For triples, the connectivity criterion left 21,374 of 489,114 rotation classes. Every maximizing class was connected. In the [follow-up](extension.md), the two-trip formula agreed with all 190 primary instances, 83 scaled instances and 590 additional triples with 21≤c≤40. Of the 590, 124 had positive gain. The sparse formula and its witness agreed with all [300 checks](sparse.txt) in its [separate plan](sparse-plan.md).

### Why the aligned timetable can be better

![Departures and remaining wait in two schedules with frequencies 2, 3 and 5 per hour](figure.svg)

**Figure 1.** A rider's remaining wait is shown against arrival time. Area divided by 60 gives the mean wait in minutes. In panel B the five-trip line is offset by six minutes. Both panels have eight distinct departure times and two redundant departures.

For (2,3,5) full alignment gives positive gaps of 12, 8, 4, 6, 6, 4, 8 and 12 minutes. The alternate arrangement gives 6, 12, 2, 10, 10, 2, 12 and 6. Their squared sums are 520 and 568. The second attains the maximum by Theorem 2. Counting distinct departures or simultaneous trips alone misses the difference. This was the unique largest triple gain. Each of the three quadruples obtained by duplicating one of these lines also reached 24 seconds.

## Rounding can obscure the upper bound

We grouped schedules by the multiset of whole-minute rounded line headways and by exact total hourly trip count. For each compatible set of exact counts we first maximized W over phases. The report width is the difference between the largest and smallest of those maxima. The width is unchanged if we subtract the evenly spaced benchmark because N is fixed. It does not measure the full range over phase choices.

| Triple count cap | Exact halves | Reports | Positive width | At least 6 s | Maximum width in minutes |
|---|---|---:|---:|---:|---:|
| 20 | Up | 1,001 | 198 | 117 | 535/429 |
| 20 | Down | 910 | 253 | 150 | 535/429 |
| 12 | Up | 286 | 0 | 0 | 0 |
| 12 | Down | 275 | 11 | 7 | 85/132 |

Both registered primary width predictions held. With counts up to 20 and ties rounded up, three reports of five-minute headways and 36 combined trips admit precisely (11,12,13) and (12,12,12). Their worst means are 1075/858 and 5/2 minutes, a difference of 74.83 seconds. The independent-phase means are much closer at 2740/2197 and 5/4 minutes. This large width is a statement about uncertainty in a bound.

For two lines the primary rounding rule produced a positive width in 16 of 169 reports, with maximum 3115/3718 minutes. For four lines with the lower cap of 10, each report identified the counts. The three-line cap and half-minute sensitivities show why extending these frequencies of ambiguity to actual systems would be unsafe.

## Interpretation

These are synthetic timetables. Trips per repeating hour must be integers, which can create exact arithmetic coincidences absent under variable running times. The rounding rule is an illustrative publication model. GTFS supports headways in seconds and distinguishes scheduled and frequency-based trips [8]. The study does not estimate how often any agency publishes rounded values or how many passengers arrive uniformly. Capacity, common destination coverage, nonuniform arrivals, timed transfers, operating constraints and travel-time differences can all matter. The exhaustive counts weight input multisets equally. No population inference or statistical significance is attached to them.

The strongest conclusion is mathematical. For three lines, a common coincidence is insufficient as a universal worst-case test, but a finite list of connected alternatives suffices. The phase-maximization criterion deserves comparison against older pooled-event literature before any priority claim. A practical validation would compare exact schedules and published summaries for a corridor where riders can genuinely use every listed service.

## Availability and references

[Reproduction guide](README.md) and [search log](sources.md), including limitations of full-text access. All numerical inputs are defined in the linked protocols.

1. Chriqui and Robillard. [Common Bus Lines](https://doi.org/10.1287/trsc.9.2.115).
2. Marguier and Ceder. [Passenger Waiting Strategies for Overlapping Bus Routes](https://doi.org/10.1287/trsc.18.3.207).
3. Ansari Esfeh et al. [Waiting time and headway modelling for urban transit systems](https://doi.org/10.1080/01441647.2020.1806942).
4. Liu et al. [Integrated Public Transport Timetable Coordination and Vehicle Scheduling with Even Headways](https://doi.org/10.2139/ssrn.4164539).
5. Cox and Smith. [The Superposition of Several Strictly Periodic Sequences of Events](https://doi.org/10.1093/biomet/40.1-2.1).
6. Proudfoot and Lampard. [The divided pooled output of several strictly-periodic point processes](https://doi.org/10.1017/S0021900200095486).
7. Vismara et al. [Can Bus Bunching Reduce Waiting Time?](https://doi.org/10.2139/ssrn.4004960).
8. [GTFS Schedule Reference](https://github.com/google/transit/blob/master/gtfs/spec/en/reference.md).
