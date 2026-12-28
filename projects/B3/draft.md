# How many amplitude matches identify nonlinear decay through an unknown detector?

*Methods note for review. Possible venues include Journal of Sound and Vibration and Inverse Problems. Results concern an idealized envelope and synthetic tests.*

## Abstract

A single decreasing trace cannot identify amplitude-dependent damping when its detector has an arbitrary increasing response. Suppose a known fraction of the signal can be passed through the same detector, and we record when the unattenuated signal later reaches each attenuated reading. For a linear-plus-power decay law, two exact matches identify the rate and normalized nonlinearity for a specified gain and power. A third match permits gain estimation when the decay is nonlinear. For ordered uncertainty intervals on both times and a common gain band, the compatible rate set is an interval. Any incompatible record has a subset of at most four matches already proving incompatibility, or three at fixed gain. Both bounds are tight. A synthetic example shows that less than 0.3% relative gain drift can erase a weak nonlinear signature.

## Motivation

Decrement methods estimate [linear and nonlinear damping](https://doi.org/10.1016/j.jsv.2006.02.005). Their precision depends on [propagation of measurement uncertainty](https://doi.org/10.1016/j.jsv.2019.05.040). Calibration of displacement may itself exploit [nonlinear optical transduction](https://doi.org/10.1063/1.5009909). Other relevant work concerns [radiometric response ambiguity](https://doi.org/10.1109/TPAMI.2003.1240119) and [power-sensor calibration using an unknown attenuator](https://doi.org/10.1109/CPEM.2010.5544323).

We ask what timing alone can establish when the readout is strictly increasing but otherwise unspecified. We study a monotone amplitude envelope. This model assumes the attenuator acts on the envelope signal before the same nonlinearity in both observations. Attenuating the displayed value, switching between mismatched channels or passing a signed oscillatory waveform through a nonlinear detector followed by averaging may give different observations.

## Inverse problem

Take A′=−αA−βA^(p+1), α>0, A(0)>0, power p>0 and q=βA(0)^p/α>−1. The primary case p=2 models cubic envelope damping. Negative q describes a reduced decay rate at larger amplitudes while preserving decay. With one direct trace H(A(t)), changing the envelope can always be absorbed into H by composition with the new inverse trajectory.

At an anchor time t compare the value H(gA(t)) with a later direct reading H(A(s)), where 0<g<1 is constant. At equality strict monotonicity removes H. Define λ=pα, h=q/(1+q) and a=g^(−p). The envelope solution yields

    exp(λs) = a exp(λt) + b,    b=(1−a)h > 1−a.

The sign of the delay change with t is the sign of β. Absolute β still requires an amplitude scale. Two exact matches determine the rate at known gain because the secant slope in exponential coordinates increases strictly with λ. With three matches the ratios of successive transformed gaps must coincide on the two time axes. In nonlinear decay the gaps expand together or contract together, giving a unique positive root when the data are compatible. This determines a and h as well. In linear decay, constant delay alone leaves a tradeoff between rate and gain.

**Uncertain times.** Give each anchor and match time an independent closed interval. Anchor windows must be positive, disjoint and increasing, and the same holds separately for match windows. Each match starts strictly after its own anchor window ends. After exponentiation write the resulting rectangle as [x,X] × [y,Y]. Each observation imposes two inequalities

    y−aX ≤ b ≤ Y−ax.

Together with the gain interval and physical constraint, these give a sharp feasibility test by elementary elimination. The [derivation](proof.md) also provides the full range of q for each λ. When the data are compatible, overlapping delay intervals admit linear damping. Two disjoint delay intervals force a sign.

**Why small contradictions suffice.** At a fixed rate, planar Helly reduces feasibility to slope and chord constraints involving at most three matches. Each constraint has an interval of allowed rates. For the chord comparison this follows by differentiating the ratio of adjacent exponential gaps. Intersection proves the full rate set has no holes. This first gives a six-match obstruction. A [separate follow-up](small.md) improves the result. For any nonempty subfamily intersection one can continuously select the minimum slope and largest intercept at each compatible rate. Convexity at fixed rate and connectedness across rates make the intersection contractible. A [topological Helly](https://doi.org/10.1016/j.topol.2005.01.036) argument then gives four matches in the three-dimensional parameter space and three in the two-dimensional fixed-gain case. The [proof](proof.md) handles the strict physical boundary and constructs tight examples by perturbing one exact match.

## Synthetic tests

The [registered grid](protocol.md) covered 4,208 triples of timing boxes, four slope ranges and five exponential bases. Direct elimination and local conditions agreed on 84,160 exact rational decisions. No sampled rate set had a hole. The mathematical argument establishes connectedness.

Use t=1,…,8, g=1/2, λ=log(2) and h=−1/2,0,1/64,1/2. Set s=log₂(4·2^t−3h). Round each match outward to grid boundaries, retaining exact times already on the grid. Use either exact anchors or a one-tick uncertainty on each side and compare known gain against [0.495,0.505]. This gives 48 deterministic experiments. All intervals contain the true rate, and nested enlargements never narrow the feasible range. The [independent check](review.md) reproduced all 96 numerical bounds within 5×10⁻¹⁰ and every linear-compatibility flag. A subsequent interval-arithmetic check bracketed decimal endpoints to within 10⁻¹⁰. All these synthetic endpoints are included. The general formulas allow open endpoints.

![Delay curves and weak-case rate intervals](crossings.png)

**Figure 1.** A. Synthetic delays for the four normalized nonlinearities. B. Exact anchors and weak positive damping. The vertical line is the generating rate. The width with gain uncertainty decreases slowly over these grids.

| Ticks per unit | Exact gain, λ/log(2) | Gain band, λ/log(2) | Linear possible |
|---:|---:|---:|:---:|
|32|[0.999878, 1.015992]|[0.985516, 1.030715]|Yes|
|128|[0.999939, 1.003922]|[0.985580, 1.018478]|Yes|
|1024|[0.999965, 1.000261]|[0.985608, 1.014774]|No|

Table entries use h=1/64 and exact anchors. At h=±1/2 the sign was identified throughout. A constant gain uncertainty and a gain that varies between observations behave differently. For a competing linear model with the same α, each exact match requires gain exp(−α(s−t)). The maximum relative change from 1/2 is 0.2943% at h=1/64, inside a ±0.5% drift allowance. It rises to 8.23% and 10.94% for negative and positive strong cases. This challenges only that specified rival.

For the obstruction test, change only the last exact match by ±10⁻⁶ for the first four strong positive matches under a gain band, or first three under fixed gain. The intact prefix forces the original law and hence contradicts the last time. All 14 single deletions admitted solutions by interval sign brackets.

## Interpretation and limits

The opportunity is to reject a damping law or bound its parameters using ordered timing boxes. A mismatch among a handful of observations could also reflect detector drift, imperfect matching or an invalid envelope model. In particular, unrestricted gain and power are confounded. At p=1 and g=1/4 one can reproduce the p=2, g=1/2 data with the same λ and h by doubling α. Holding g=1/2 rules out that alternative for three exact nonlinear matches.

The detector must preserve ordering at the relevant amplitudes. Saturation, finite comparator noise, amplitude-dependent timing jitter and miscalibrated attenuation need independent bounds before field use. No stochastic coverage, accuracy on a real sensor or direct inference about an oscillating mechanical coordinate follows from these synthetic tests.

[Source search and access limits](sources.md) · [Reproduction](README.md)
