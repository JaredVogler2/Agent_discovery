# Design addendum • A periodic six-by-four ribbon pair

This is a theoretical variant of the [AA4 candidates](../AA4/disclosure.md). No manufacturing or physical performance test has taken place. No patentability, ownership, authorship or inventorship determination is made.

## Candidate and use

A pair of coupon designs could test whether a tensile-only screen overlooks a shear constraint in mixed-width woven ribbons. Choose center pitch one, ribbon widths 0.50 and 0.25, common vertical thickness 0.04 and a modeled maximum center rise per horizontal distance of 0.50. Broad rows are 0 and 3. Broad columns are 0 and 1. Use the same material per unit width throughout. Repeat each panel independently. A one places the horizontal row on top.

| Row | A | B |
|---:|---|---|
| 0 | 0110 | 0011 |
| 1 | 1100 | 1001 |
| 2 | 1100 | 1001 |
| 3 | 1001 | 1100 |
| 4 | 0011 | 0110 |
| 5 | 0011 | 0110 |

![Two repeat units with highlighted broad-row and broad-column intersections](pair.png)

A broad row changes sides between columns 0 and 1 only in A. Both panels have equal total traveling width for each full signed marked cycle in each direction. Therefore any independent ribbon energy proportional to traveling width and depending on that full cycle yields identical modeled axial curves, even with periodic internal relaxation. Under [the kinematic assumptions](proof.md), A reaches its geometric shear limit at 32.95376° and B at 40.49118°. The difference is 7.53742°. Neither number predicts a physical buckling angle. The potential use is a controlled model pair or test of the limits of tensile screening.

## Sensitivity, alternatives and prior work

Increasing only the broad row material coefficients by 1% in the stated dimensionless energy yields a maximum absolute row derivative separation of 0.00005493 on the registered grid. Squaring the traveling width in the energy yields a gap up to 0.00137321. These are model derivatives under different weighting laws. The equality cannot be assumed for compressed yarns, width-dependent stiffness per unit width or connected internal variables across ribbons. Equal widths remove the geometric contrast. The [general construction](proof.md) gives variants for p/q>1 at the cost of 2(p+q) rows under its assumptions.

[Prior-art screening](sources.md) identified established yarn mechanics, geometry and woven simulation. The AA4 example uses a different six-by-six pattern and matches independent spans. This variant preserves weighted full cyclic histories. Patent searches were blocked. A formal claims and patent review is outstanding.

For validation, measure thickness, widths, pitch, crimp and independent tensile and bending behavior by ribbon type. Use many repeat units with controlled edge conditions. Check axial curves, shear trajectories, local contact, slip and wrinkling on repeated separate samples, with a uniform-width control. Verify the assumed slope and height constraints before comparing any observed onset with this geometric model.

## Public record

All dates below are 28 December 2026 UTC. The prior AA4 plan and pair appeared at [676b71d](https://github.com/JaredVogler2/Agent_discovery/commit/676b71d) and [920fd6f](https://github.com/JaredVogler2/Agent_discovery/commit/920fd6f). AE2's construction plan appeared at [4d65c32](https://github.com/JaredVogler2/Agent_discovery/commit/4d65c32), inverse plan at [2af1652](https://github.com/JaredVogler2/Agent_discovery/commit/2af1652), positive-coupling plan at [a881679](https://github.com/JaredVogler2/Agent_discovery/commit/a881679), and calculations and diagrams at [1707ebb](https://github.com/JaredVogler2/Agent_discovery/commit/1707ebb). Public disclosure may limit patent opportunities.
