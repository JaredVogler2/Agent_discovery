# Independent check of the tangency exponent

Before receiving numerical outcomes, the lead considered the reduced preserved-order model in the [protocol](protocol.md). A fixed change of coordinates and nonvanishing row scalings affect constants only. Let ε be the largest discrepancy between two reduced ratio triples divided by the smaller absolute reduced gain. Multiply through by both denominators. Inverting evaluation at the three distinct phases bounds every coefficient of

    k(1+bz)(1+c′z) − k′(1+b′z)(1+cz)

by a schedule-dependent constant times ε times the smaller gain. The constant term permits replacing k′ by k in the other terms at cost O(ε) after normalization. This gives Δb−Δc=O(ε) and bc′−b′c=O(ε), where Δ denotes unprimed minus primed. Hence

    |Δb| max(|b−c|, |b′−c′|) ≤ C ε.

Disjoint compact disks give Lipschitz recovery. If two disks of radii R and T touch externally at p, projection onto the common normal gives

    |b−c| ≥ |b−p|²/(2R) + |c−p|²/(2T).

Each disk inequality after translating p to zero bounds the inward normal component below by squared distance divided by diameter. At least one of b,b′ lies at distance ≥|Δb|/2 from p. Thus |Δb|³ ≤ 8RCε. The linear relation gives the same exponent for Δc at small ε. The inverse disk automorphism is smooth on this compact set. Equality of outputs forces equality even at the shared point. In contrast, distinct points of an overlapping interior give identical constant reduced maps by choosing b=c in each case.

For the registered tangent construction, the reduced ratio is 1+8t²z/(1+cz). Comparing opposite imaginary perturbations gives a gap of magnitude 16t³ divided by |(1+c₊z)(1+c₋z)| at every unit node. The [rational audit](independent.py) compares the squared denominators and verifies the wheel bounds through the inverse transform. The [last ratio](independent.txt) approaches eight, with cubic coefficient approaching 64. The parameter distance is at least 2t. Any uniform inverse exponent strictly above one third therefore fails on this family.
