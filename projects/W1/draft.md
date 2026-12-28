# Recovering illumination alias order from two rolling-shutter exposures

*Methods paper for evaluation. Potential venues include IEEE Transactions on Instrumentation and Measurement and Applied Optics. No authorship or submission decision.*

## Abstract

A rolling shutter samples a periodic source at successive row starts while averaging over finite exposures. Unknown gain makes a raw amplitude comparison unreliable. For a stationary two-harmonic source we derive a gain-independent ratio of complex harmonic products that measures a signed cosine of fractional cycles per exposure. For nine signed alias orders, exposures of one and four fifths of a row period leave at most two orders to distinguish by frame phase. At a nominal spacing of 1000.5 row periods, timing uncertainty strictly below 0.1 row periods suffices outside stated line degeneracies. We construct identical raw rows at equality. A second design with exposure ratio 1/9 removes the need for the frame clock in the ideal model. A bounded-error decoder for the first schedule returned a single order on 4,029 of 4,032 simulated 16-bit grid cases and on 1,151 of 1,152 new 16-bit cases with continuous frequencies in guarded bands. No generated truth was excluded. Lower resolution, signal attenuation, and unavailable fractional-line controls are material limitations. There is no camera validation.

## 1. Problem and relation to prior work

During a short passage of spatially uniform light, each row can serve as a temporal sample. [Multiple rolling-shutter frames](https://doi.org/10.1117/12.2529458) have been used to estimate periodic signals beyond the usual frame Nyquist frequency. [Fringe-marker vibrometry](https://doi.org/10.1109/JSEN.2026.3743907) exploits the same row timing. We address a different ambiguity. Even with perfectly read stripes, frequencies separated by the row sampling rate can agree at every row start. A single unknown modulation amplitude can absorb their different shutter attenuation.

[Fan and Wang's simulation design](https://doi.org/10.6084/m9.figshare.35202178) already uses exposure brackets and timing dithers for flicker metrology. The deposited design uses 21 μs rows and an 80–1,250 Hz fitting grid. Our model admits frequencies up to 4.5 cycles per row and considers independent positive gains. [Harmonic phase closure](https://doi.org/10.1364/OL.613987) already removes an unknown initial angle in optical metrology. [Nonuniform sampling](https://doi.org/10.1109/ICASSP.2007.367132) and [off-grid fundamental estimation](https://doi.org/10.1109/TASLP.2017.2775800) likewise predate this work. Our proposed contribution is the exact signed transfer ratio for two rectangular shutters, its sharp timing boundary for one schedule, and a conservative order list when frequencies are continuous. The [search log](sources.md) documents remaining prior-art uncertainty.

## 2. Observation model and main result

Row r starts at time r d in frame one and T+r d in frame two. Illumination has a fundamental at f and a second harmonic at 2f, each with arbitrary nonzero complex amplitude constant across both frames. Each image is an ideal rectangular average times its own unknown positive gain plus a frame-constant offset. No exposure adaptation within a frame, nonlinear response or spatial pattern is allowed.

Write fd=|n+x|, with n∈{−4,…,4}, 0<x<1/2. A negative signed frequency simply conjugates the waveform coefficients. Exclude x∈{1/5,1/4,1/3,2/5} for the exact theorem. Let A_j and B_j be the complex coefficients at x and 2x cycles per row in frame j. With nine or more consecutive rows, x and these coefficients are uniquely represented under the model. In fact the difference of two competing first frames has at most nine exponential terms including DC. Its Vandermonde matrix is nonsingular for distinct lines. The exclusions prevent line collisions or swapping the identities of fundamental and harmonic.

For exposures d and αd define y=n+x, u={αy}, ρ=T/d and J_j=B_j conjugate(A_j)² / |A_j|³. Braces denote fractional part. For nonzero observed fundamentals,

    J_2 cos(πx) = J_1 cos(πu)
    arg(A_2/A_1)/(2π) = ρ y + (u−x)/2   modulo one.

These identities follow by integrating an exponential over a rectangle, whose transfer for w cycles is exp(iπ{w}) sin(π{w})/(πw). The signed cosine is one-to-one for fractional parts between zero and one. Discarding phase in the harmonic product would lose this distinction. [The derivation](proof.md) also handles disappearance of the second harmonic in frame two.

![Two exposures and the nine candidate orders](design.png)

*Figure 1. An exposure of 4d/5 places orders into five classes by the signed product. At the half-integer frame spacing, members of a two-order class differ by half a cycle of frame phase.*

**Timing theorem.** For α=4/5 and |ρ−1000.5|≤δ, the order is uniquely determined whenever δ<0.1. Indeed two candidates with the same u must differ by five orders. Their signed frequencies have opposite signs with absolute values summing to five. The frame phases are nominally half a cycle apart, and separate timing choices can shift their difference by at most 5δ. At equality, x=0.3, y=−0.7 and y'=4.3 at ρ=1000.4 give identical rows after rescaling signed input coefficients by y'/y. Integer-line shutters combined with integer frame spacing can likewise leave exact collisions. If the second harmonic vanishes, an additional example in [Section 2 of the proof](proof.md) uses different permissible timing and gain to hide an order change.

For δ≤0.06, the order remains unique given feature errors bounded by 0.00001 cycles per row in x, 0.02 cycles in u and 0.025 cycles in the corrected clock residue {ρy}, even if |α−0.8|≤0.001. This follows from the [pairwise inequalities](checks.txt) and requires valid estimates. Weak lines can violate those error budgets. Uncertainty in d leaves a physical frequency interval even for a single order.

## 3. Prespecified numerical tests

The [first protocol](protocol.md) fixes 256 rows, 28 Fourier grid frequencies, nine orders, harmonic ratios 0.1 and 0.4, two gain assignments, and four timing corners, totaling 4,032 cases. Positive-frequency cosines have seeded independent phases. The row period varies by ±20 parts per million about 20 μs. The frame gap varies by ±0.6 μs about 20.010 ms. These intervals imply |ρ−1000.5|<0.06. Simulations use exact rectangular averages with 0.5 offset and gains 0.15 and 0.30 in either order, with no clipping. Rounding to b-bit levels in [0,1] bounds each row error by 0.5/(2^b−1).

For a grid tone, if the first-frame DFT peak exceeds its runner-up by more than twice the error bound, the dominant line identifies x. Otherwise all orders survive. For each candidate we clear the denominators of the harmonic equation and bound product errors by expanding the absolute factors with their coefficient uncertainties. For phase, a coefficient disk excluding zero bounds angular error by the angle to its tangent. Retain candidates satisfying both necessary tests. A nonsingleton can reflect slack in these bounds or genuine ambiguity.

The [second protocol](offgrid.md) uses 512 rows and 1,152 fresh cases. Folded x is uniform on [0.06,0.23] ∪ [0.27,0.31] ∪ [0.36,0.44]. The harmonic cap resolves line identity even within the bands containing 1/5 or 2/5. A Dirichlet-kernel bound localizes x to within one bin of the strongest peak when that peak exceeds ten times the error. We subdivide that window and fit five complex columns for DC and both signs of the two frequencies. The midpoint residual and coefficient error bounds account for both row error and frequency uncertainty. Each terminal box receives an enlarged harmonic and phase test. The [proof](proof.md) establishes coverage in exact arithmetic. The implementation uses conservative floating-point margins but lacks formally verified rounding.

We count one-order lists and any loss of truth, preserving abstentions. An off-grid comparison deliberately treats the nearest peak as exact, to test the effect of violating the grid assumption. The two simulation panels have different frame lengths and frequency domains. We draw no causal conclusion by comparing their aggregate rates.

## 4. Results

[All four raw collision examples](checks.txt) agree to within 10⁻¹⁰ full-scale units across 512 row values each. The unquantized grid identities met the 10⁻⁸ tolerance. No true order was lost by the registered bounded-error tests on either panel. On continuous inputs the actual x also lay in an accepted box of its correct order in every case.

| Grid precision, 4,032 cases | Peak abstentions | Frame phase alone | Harmonic alone | Unsigned harmonic with timing | Signed harmonic with timing |
|---|---:|---:|---:|---:|---:|
| 10 bits | 104 | 124 | 428 | 888 | 1,320 |
| 12 bits | 0 | 176 | 448 | 2,255 | 3,155 |
| 16 bits | 0 | 222 | 448 | 3,853 | 4,029 |

Each method column counts singletons, including peak abstentions in the denominator. The combined method exceeded 80% at 16 bits and improved on either individual method by more than the predicted 25 percentage points. At 12 bits the joint method certified 1,368 of 2,016 weak-harmonic cases versus 1,787 of 2,016 stronger cases. Timing corners yielded 752–813 singletons of 1,008. Substituting alternating row errors or a sinusoidal error at the second line for 12-bit quantization yielded 3,150 or 3,165 singletons, respectively. The [independent grid implementation](independent.py) reproduced all four 16-bit method counts.

![Grid comparison and order-specific continuous results](rates.png)

*Figure 2. Single-order rates for the 4/5 schedule. The continuous panel shows the joint decoder. Each order has 128 cases per depth.*

| Continuous inputs, 1,152 cases | Joint singletons | Peak abstentions | True order lost by peak rounding | Wrong singleton from peak rounding |
|---|---:|---:|---:|---:|
| 12 bits | 880 | 11 | 841 | 315 |
| 16 bits | 1,151 | 0 | 974 | 73 |

Both 16-bit predictions held. The continuous decoder exceeded 75% and the invalid rounding comparison lost more than 10%. Timing depends on approximately 1,000 times the folded frequency, so even a fraction of one Fourier bin can materially change the clock test. The lead [independently checked](rounding.py) the 974 rounded losses. The [interval run](continuous_summary.csv) visited 114,640 boxes across 16-bit cases. The largest true-order hull width was 4.30×10⁻⁶ cycles per row or less. At 12 bits the 11 peak abstentions retained the full guarded domain. Order −4 yielded 43/128 singletons at that precision, while orders −1 and 0 each gave 128/128. These are deterministic test counts under fixed design choices. No sampling independence is assumed.

## 5. Is the second clock necessary?

A [separately registered schedule comparison](schedule-plan.md) addressed this question after the first results. With α=p/9 and p=1,2,4, no two of the nine orders have the same u because p is coprime to nine. The signed product therefore suffices in the noiseless model without knowledge of frame spacing. This does require support for shorter shutters. The [fresh-phase experiment](schedules.md) kept the Fourier grid and compared equal post-averaging gains with a model scaling the second signal by exposure duration.

The predicted harmonic-only success of at least 90% at 16 bits for 2/9 held under normalized gain (3,952/4,032). Its predicted advantage over the 4/5 joint baseline at 12 bits failed (2,408 versus 3,155). In a comparison selected after seeing the schedule results, 1/9 yielded 4,032 harmonic-only singletons at 16 bits under both gain models. Its 12-bit harmonic-only count fell from 2,543 normalized to 1,325 under fixed conversion gain. The 10-bit joint ranking of 1/9 against 4/5 reversed between those gain models. Thus timing can help even when ideal arithmetic makes it redundant. The shorter schedules were tested only on the Fourier grid.

## 6. Limits and practical test

The proof concerns a stationary, spatially flat, two-harmonic source observed through ideal rectangular integration. Brightness drift, a weak or missing second harmonic, additional spectral lines, saturation, motion, texture, color processing or per-row timing variations may invalidate the model. No shot noise or read noise was simulated. An absolute row error guarantee must cover those effects before a list could serve as a physical certificate. A single remaining order does not imply point identification in hertz.

[Android metadata](https://developer.android.com/reference/android/hardware/camera2/CaptureResult) illustrate access to exposure and row timing, including possible rounding of requested settings. They cannot establish that the tested exposures or timestamps are achievable. An appropriate bench comparison would measure actual shutter impulse response and timing against a photodetector, vary the harmonic ratio, include an integer-shutter control and retain all wrong singletons and abstentions. The [technical disclosure](disclosure.md) distinguishes proposed hardware from implemented software.

[References and prior work](sources.md) · [Full proof](proof.md) · [Independent checks](review.md) · [Replay](README.md)
