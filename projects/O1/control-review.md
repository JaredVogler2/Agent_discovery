# Independent check of continuous acceleration

The lead registered [an alternative formulation](control-plan.md) before examining outcomes. Using Python 3.12, NumPy 2.3.5 and SciPy 1.17.0 run

~~~sh
python3 -B control.py 2016 > control2016.csv
python3 -B control.py 2020 > control2020.csv
python3 -B compare.py development
python3 -B compare.py reserved
~~~

For one unit step with velocities v,w and positions p,q, d=w−v is the integral of acceleration and r=q−p−(v+w)/2 its integral weighted by 1/2−t. At fixed d the largest r under bound A>0 uses +A until (1+d/A)/2 and −A thereafter. Subtracting the weight at the switch when comparing controls leaves the integral difference unchanged and makes the integrand favor this choice on both sides. Reversing time negates r and mixing fills the interval. Hence 4|r|≤A−d²/A and |d|≤A suffice. Neighboring steps share positions and velocities.

Apply 4|r|+2td≤A(1+t²) at t=j/32, −32≤j≤32. Endpoints enforce |d|≤A. The omitted violation is at most A/4096 since the nearest tested t to d/A is within 1/64 and the shortfall is A(t−d/A)². Increasing A by A/4096 covers it. At A=0 endpoints force d=r=0.

Selections agreed on storms, lengths and starts, 86 in development and 65 in replication. All main triple scores agreed within 10⁻⁷. Every main discrete and continuous bracket overlapped the independent numerical estimate or bracket within that tolerance. This floating-point check cannot replace the investigator's exact arithmetic.

## Check of the investigator's twofold bound

The peak argument covers nonzero widths and flat maxima. For A>0 the compact symmetric set of bounded-control second differences at unit bound has interior, since the hat functions are linearly independent. Compactness follows from weak-star compactness of the bounded controls. Separation at first contact with the box image gives a nonzero functional. Its hat sum f forces acceleration A sign(f) wherever f is nonzero, up to null sets. Its slope jumps, including endpoint jumps after extending by zero, are the coefficients minimized over the position box.

After possibly negating the entire coordinate problem, take a positive global absolute peak M at a downward kink j. For a plateau take its left endpoint. There must be an upward kink on either side to rise from and return to zero slope. Between the nearest such kinks i,k the function is concave. Chords from values ≥−M to M imply positivity on the open halves next to j. The normalized triangle for the i,j,k divided difference puts three quarters of its mass there. Even with opposite acceleration everywhere else, twice the second divided difference is at least A/2. Since positions at i,k minimize and j maximizes their allowed coordinates, this also bounds the interval triple from below. Thus A≤2T. If A=0 the bound holds immediately. This assessment followed the investigator's proof outline, separately from the pre-outcome numerical check.

## Exact threshold follow-up

After seeing the 21 reported equalities the lead wrote [a separate direct integrator](endpoint_check.py). Run `python3 -B endpoint_check.py` after generating the endpoint file. For each initially open run and box selection the checker reconstructs every input interval, finds a triple forcing at least 1/5, checks every acceleration and infers initial speed from the first displacement. Advancing position and speed by constant-acceleration equations in steps of 1/64 reaches every witness position exactly using rational arithmetic. The check covered all 21, including three development and five reserved main cases. Hence none of these examples exceeds the strict threshold.

A second Crossref title screen on 2026-12-28 UTC requested the first six bibliographic matches per query.

- interpolation intervals second derivative minimal norm spline noisy data near interpolation Schoenberg
- smooth selection set valued functions real line divided differences interval derivatives
- interpolation imprecise data minimal curvature error perfect splines W infinity
- interpolation inequalities bounded second derivative error intervals curve fitting Chebyshev splines

The metadata included [Minimal-norm-derivative spline function in interpolation and approximation](https://doi.org/10.3103/s0278641908040031) and [Perfect splines and Hermite-Birkhoff interpolation](https://doi.org/10.1016/0021-9045(79)90047-9). Titles alone leave open whether the interval statement is known. See the [investigator search](sources.md) for the exact-value precedent.
