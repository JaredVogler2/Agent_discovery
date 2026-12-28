# Technical disclosure for evaluation • Two-exposure row-alias decoder

**Status.** Mathematical design and reproducible software simulation. No sensor prototype has been tested. The priority and patent search is incomplete. No determination of inventorship, ownership, patentability or freedom to operate has been made. No filing or external submission has been authorized here.

## Public history

The project lead reports these public repository milestones on 2026-12-28 UTC. Public disclosure may limit patent options. Anyone considering legal action should preserve and verify the actual public versions and timestamps with qualified counsel.

| Record | Technical material |
|---|---|
| [31aa2f7](https://github.com/JaredVogler2/Agent_discovery/commit/31aa2f7) | Initial public research question |
| [f53504b](https://github.com/JaredVogler2/Agent_discovery/commit/f53504b) | Two-frame schedule, signed harmonic relation, timing margin and list test plan |
| [3ff755d](https://github.com/JaredVogler2/Agent_discovery/commit/3ff755d) | Grid code and continuous-frequency extension plan |
| [0736783](https://github.com/JaredVogler2/Agent_discovery/commit/0736783) | Continuous interval implementation |
| [75d3945](https://github.com/JaredVogler2/Agent_discovery/commit/75d3945) | Schedule alternatives proposed by the lead |

The simulations, derivations and draft here are AI-generated project work. The record supplies no basis to assign human inventorship. Consult the repository contribution log separately.

## Purpose and architecture

Under flat illumination with one stationary tone and its second harmonic, many physical frequencies produce the same spatial stripes at one row delay. Changing gain can mask the informative attenuation. A two-frame readout uses a controlled fractional exposure and the relation between the two complex Fourier lines. The decoder either bounds the surviving orders or abstains. A candidate application is a controlled optical test fixture for a repetitive light source of known spectral form.

![Two shutter lengths and the order classes separated by timing](design.png)

1. A timing controller provides a stable row-start interval d, shutters d and 4d/5, and a gap of 1000.5d between corresponding row starts. One illustrative digital clock uses ten ticks per row, shutters ten and eight ticks and a 10,005-tick gap. The sensor must actually support these starts and durations. A coarse integer-line shutter cannot implement this schedule.
2. A calibrated, unsaturated linear sensor averages a uniform patch in each row. A constant offset and positive gain may vary by frame. Reject motion, clock modes or source drift violating calibration. Time calibration requires bounds on d and T/d, including timestamp uncertainty.
3. Estimate the two complex lines and the folded frequency. For x in cycles per row, take fundamental A and second harmonic B at 2x using complex indexing. The normalized product B conjugate(A)²/|A|³ cancels frame gain and time origin. Its ratio across the two shutters isolates the fractional exposure in cycles by a signed cosine. At the proposed ratio it groups signed orders by residue modulo five.
4. Compare relative fundamental phase across frames after subtracting the shutter phase. Orders sharing an exposure residue are then separated by half a cycle at nominal timing. For each candidate retain the entire clock uncertainty interval. For fewer than 0.1 row periods of ratio uncertainty the noiseless nine-order model is unique away from the exceptional frequencies. At the boundary a raw collision exists.
5. In bounded-error operation, avoid dividing by weak lines. Test differences of products with error margins and subdivide the row-frequency range. Return candidate order and physical-frequency intervals. Require a singleton order and separately gate the physical width if the application needs a precise frequency. Treat unbounded systematics as a reason to withhold a certificate.

See [proof and failure examples](proof.md) and [replay instructions](README.md).

## Variants and measured tradeoffs in simulation

- In [the grid comparison](experiment.txt) with 4d/5 at 12 bits, combining signed harmonics and timing yielded 3,155/4,032 singletons. Timing alone yielded 176 and the signed product alone 448. Using magnitude only with timing yielded 2,255. In the 512-row [off-grid transfer](continuous.txt), the interval decoder yielded 880/1,152 at 12 bits and 1,151 at 16. All generated candidates survived. These are conditional test results on integrated synthetic rows.
- A [simpler alternative](schedules.md) uses exposures d and p d/9 for p=1,2,4. It can identify all nine orders through the signed product alone in the ideal model because residues are distinct. A common calibrated row spacing is still necessary, but interframe time need not be known. With the shortest exposure, harmonic-only lists were singletons in all 4,032 fresh 16-bit cases in both gain models. At 12 bits they fell to 2,543 with normalized gain and 1,325 with fixed conversion gain. Adding timing recovered 3,793 and 3,634 respectively. Hardware supporting a short exposure should evaluate this alternative. The most favorable noiseless residue spacing need not optimize the photon budget.
- Integer-line shutter settings are a failure control when frame spacing also has an integer number of rows. Without a second harmonic, positive gains can absorb the remaining changes in amplitude for distinct admissible explanations. Additional unrelated harmonics may alias into the selected lines.

## Boundaries and next test

[Prior art](sources.md) includes bracketing, harmonic closure, rolling-shutter light sensing, nonuniform sampling, optical camera communication and bounded-error estimation. The candidate distinction is a specific normalized signed transfer across two rectangular exposures, combined with the choice of residue schedule, explicit clock tolerance and an ambiguity-preserving decoder. Broad claims to these components would be unsupported. Potentially overlapping patent records could not be inspected.

A bench evaluation would need a calibrated programmable waveform, an independent photodetector and timing instrumentation to measure actual row starts, integration kernels and gain linearity. Compare the fractional schedules against integer-line exposures using the same optical signal, including frequency drift, weak second harmonics, shot noise, read noise, higher harmonics and saturation. Record any incorrect singleton as a failure, separately from abstention. No test equipment purchase, external outreach or publication is proposed without explicit approval.
