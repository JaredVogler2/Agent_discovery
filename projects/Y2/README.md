# Y2 • Passive resonances in a nonuniformly warm bore

A weighted two-opening measurement separates ideal monotone cooling from uniform tuning under the specified model and error budgets by at least 0.9268 cent. A loaded side hole changes the result. In six of 15 layouts a smooth 20 mm front beginning at 80 mm gives both readings compatible with uniform tuning. These are analytic and simulated results only.

[Research note](manuscript.md) · [Source review](sources.md) · [Independent checks](review.md)

1. [Primary protocol](protocol.md) 84e6836. The [design grid](design.csv) is the sole external input to the simulation. [Opening weights](weights.csv) are in units of 1/10000. [Location bounds](bins.csv) are weighted lower contrasts and margins after twice the weighted error allowance.
2. [Branch plan](branch-plan.md) 3f65a85. This follow-up tested downstream loading after the ideal model and terminal vent results. [Cold modes](cold.csv) give the selected one-based ranks and the ten lowest frequencies. [Layout summary](summary.csv) lists weighted failures and simultaneous two-contrast overlaps separately.
3. [Smoothing plan](smoothing-plan.md) 89d2c86. Ramp locations selected after inspecting the jump results. [Continuous solutions](smooth.csv) include comparisons against 128-slab approximations.

## Reproduction

Use CPython 3.12.14 and [pinned versions](requirements.txt) from here or an empty folder containing the Python files and design.csv. No downloads or external solver files required.

~~~sh
set -e
python3 -B design.py > design.txt
python3 -B pressure.py > pressure.txt
python3 -B independent.py > independent.txt
python3 -B branches.py > branches.txt
python3 -B determinant.py > determinant.txt
python3 -B smooth.py > smooth.txt
python3 -B figure.py
~~~

Dimensions are millimeters, temperatures kelvin, frequencies Hz and detunings cents. In [ideal](ideal.csv), [terminal vent](vent.csv) and [branched](branch.csv) files the jump ID denotes drop position. The steps ID references [shares of total log-impedance drop](profiles.csv) at the indicated positions. Row 0 is equal shares and rows 1–100 use NumPy default_rng(8243) and a Dirichlet draw. The vent and branch contrast change subtracts the cold geometry baseline. Margin subtracts twice the weighted budget. Each branch overlap flag tests both absolute contrast changes individually.

The [high-precision calculation](independent.txt) checks the certificate and single-jump cases independently. [Direct determinant scan](determinant.txt) columns give bore length, vent radius, two selected ranks for each opening, minimum jump margin, minimizing position, nonpositive margins and simultaneous overlaps. Numerical last digits may vary by solver and platform.
