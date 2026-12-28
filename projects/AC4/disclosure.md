# Technical disclosure • Twelve-collector radial and directional irrigation test

**Status.** Analytical candidate for evaluation. No instrument was built, no physical performance gain was measured and no patentability, authorship or inventorship is asserted.

## Specific arrangement and operation

![Ten disks on one ray, with two additional disks completing a 120-degree triad at the third station](layout.png)

Set a reference frame at the isolated sprinkler head. Place ten equal circular collecting openings of diameter 0.20 m on a line at (0.6+1.2j,0) m for j=0 through 9. Put two identical openings at (−1.5,±1.5√3) m. The third station at (3,0) thus also belongs to an equilateral three-station ring. Diagram marker sizes are enlarged. Test a 12 m throw model with a separate volume reference, fixed run duration, horizontal openings and calibrated volume per opening area. Normalize depths so the reference cone has unit central depth. In this model the volume must equal 48π square metres times one depth unit.

A processor can use these steps.

1. Store the maximum absolute reading discrepancy ε from the reference cone's *disk averages*, including bounded instrument error. Reject application of the guarantee if model prerequisites or discharge cannot be established.
2. Use the 3 m triplet range to limit the first angular harmonic via the [disk contrast inequality](proof.md). The three readings share an unknown radial average. Their differences isolate the directional variation.
3. Propagate its largest compatible amplitude into radial observation tolerance. Apply the radial lower envelope, periodize at 12 m square spacing and integrate the lowest quarter of the envelope, padding numerical error. Deduct the directional field penalty. Report a conditional pass only when this lower bound reaches 0.80. Otherwise report unresolved.

## Modeled comparison

The [registered class](angle-plan.md) has a single common direction, a normalized nonnegative radial modulation with slope at most 0.5/m and a maximum somewhere from 2 to 4 m. The azimuthal mean has slope magnitude at most 0.18/m. All heads are identical and share the orientation. At ε=0.0005 the conservative guarantee is 0.808305. The same number of cans anywhere along one ray admits a transverse pattern with DU at most 0.796895 under *exact* cone readings. This is an information advantage conditional on the full class, reference readings and exact volume. The error requirement is stringent, equivalent to 0.005 mm at a 10 mm central depth. The geometry does not remove the need for external physical justification of the assumptions.

## Variants and verification needs

Rotating the entire arrangement or scaling all lengths with throw while scaling slope limits inversely preserves the model proof. Additional common-radius triplets might cover uncertainty about the lobe location. Additional azimuths could screen higher harmonics. These additions require new analysis. In particular, a second harmonic can alias into the first at three angular samples.

A physical trial should first estimate actual errors in collector area, placement, splash, evaporation, spray interruption, pressure and discharge. Compare simultaneously with a dense independently calibrated two-dimensional pattern under measured wind. Check inferred angular direction versus radius and the within-run stability of the spray. Reject extrapolation if angular phase changes with radius, heads differ or the peak falls outside the calibrated band. A finite field also needs edge corrections. There are no measured savings, accuracy estimates or deployment recommendations.

## Related work and public history

Collector effects, radial interpolation and wind distortion are established in the [search log](sources.md). Three-point harmonic sampling is standard. The candidate combination is the shared station, specific spread of radii and the conditional computation from finite disks to a whole-cell decision. Patent searches returned access errors. A professional prior-art and claims review would be required.

Public repository milestones on 28 December 2026 UTC were the radial plan [a6dbb28](https://github.com/JaredVogler2/Agent_discovery/commit/a6dbb28), radial tests [aab7c65](https://github.com/JaredVogler2/Agent_discovery/commit/aab7c65), directional layout and plan [720dc96](https://github.com/JaredVogler2/Agent_discovery/commit/720dc96) and angular evidence [077d3ae](https://github.com/JaredVogler2/Agent_discovery/commit/077d3ae). Prior public disclosure can limit patent opportunities. No filing or external contact was made.
