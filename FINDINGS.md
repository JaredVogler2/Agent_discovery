# Findings worth a closer look

2026-12-28 UTC · Selected from [the research index](README.md) for strength of verification, relevance to a decision and clarity of the remaining uncertainty. These are AI-generated research candidates. Internal checks used separate calculations by the same model family. No external peer review, priority determination, patent clearance or real-world deployment is implied.

## 1. Which measurements are enough to validate a crystal model?

**Strongest theoretical candidate.** Two explicit interactions on a triangular lattice agree on bulk energies, forces and harmonic responses over a range of uniform deformations. They even agree on fixed-site vacancy energies and forces. Yet one interaction admits a local displacement that lowers energy at a vacancy, while the other is stable there.

The change occurs through a mode confined to six neighboring sites at the critical parameter. In the specified vacancy chain, a separate parameter makes three vacancies unstable even though one or two are stable. Direct differentiation, exact polynomial interpolation and independent elimination give complementary checks. The construction demonstrates a blind spot in the specified validation measurements. It does not establish how often a fitted material model fails this way.

**Next decisive check.** Test whether a small set of defect force probes distinguishes similar ambiguities in published potentials. Resolve priority relative to work on defect stability and nonunique potential fitting.

[Manuscript](projects/P1/draft.md) · [Proof](projects/P1/proof.md) · [Independent checks](projects/P1/review.md) · [Literature](projects/P1/sources.md)

## 2. How much does a solar plant's equipment list tell us?

**Strongest applied candidate.** Two layouts with the same generator and battery ratings can recover different amounts of excess solar energy. A simple calculation sorts inverter branches by storage per unit of AC capacity. A network flow argument proves that only prefixes of this order need checking under the model.

For 48 tightly coupled US rating sets in 2025, the model permitted at least a 20% difference in 22 cases at an export limit equal to AC nameplate. Only five cases met that criterion at 90% of nameplate. Ratings came from EIA. The solar day, wiring and limit were assumed. For this day, a [profile condition](projects/P3/interval.md) explains why a large gap always persisted up to full export. A different day defeats that pattern.

**Next decisive check.** Look for publicly documented inverter-level layouts, binding export limits and actual dispatch. The rating results alone cannot estimate plant losses or savings.

[Manuscript](projects/P3/manuscript.md) · [Cut formula](projects/P3/cut.md) · [Data and literature](projects/P3/sources.md)

## 3. Can three radiocarbon layers agree two at a time?

**Most instructive sensitivity result.** A synthetic example uses published IntCal20 and Marine20 curves. Each pair of layers can share a reservoir correction, yet no single correction fits all three under a common standardized marine curve shift. Reconciling all three requires a spread of at least 787/75, about 10.49 radiocarbon years, in the modeled marine errors at the specified tolerance.

With independently variable pointwise errors the original prediction failed. An exact check over 27,341 events and cells shows why the proposed contradiction cannot arise under those bands with strictly separated calendar supports. In the example, permitting a five-year difference between paired sample ages also makes the required spread zero.

**Next decisive check.** Establish which error dependence and sample synchrony can be justified for a real sequence of layers. This example supplies no evidence of historical change in any regional reservoir.

[Manuscript](projects/Q1/draft.md) · [Proof and checks](projects/Q1/review.md) · [Data and literature](projects/Q1/sources.md)

## Further candidates

- [Oscillator damping](projects/B3/draft.md) identifies sharp contradiction sizes for ordered crossing times. Three matches suffice at known gain and four with gain uncertainty. [The proof](projects/B3/proof.md) assumes one shared strictly increasing detector response. A small gain drift mimicked the weak nonlinear example.
- [Seismic timing](projects/P4/draft.md) gives an asymptotically sharp effect of event order for a designed network with drifting clocks. Field schedules and drift limits remain open.
- [Repeat counts](projects/H7/draft.md) characterizes which patterns of repeat use fit daily starts and ends when those endpoints can be paired freely. Independent enumeration matched 617,309 synthetic records. Partial linkage would change the problem.
- [GNSS layout](projects/Q2/draft.md) shows a station-ranking reversal using real coordinates and simulated motion. The reversal disappears under the shortest tested fault model.

See [open research decisions](JARED_REVIEW.md) for follow-up questions and the human contribution record.

