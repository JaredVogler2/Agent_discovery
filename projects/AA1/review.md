# Internal review and continuous design

The lead [independently checked](independent.py) both quartets before comparing LP results. With four speeds, the cofactor contrast annihilating 1, x, x² gives a bound using the minimum alternative scale 80. Exchanging x and xⁿ gives a second bound using the minimum Newtonian scale. Fitting an alternating residual and scaling until both coefficients are at least 80 matches the larger bound while the other nuisance limits are slack. [Crossings](independent.txt) agree in both directions.

## Between the grid points

The [additional plan](continuous-plan.md) followed the grid comparison. Write d=|n−1|, s=sign(n−1). For each sign [continuous.py](continuous.py) proposes a four-point equioscillating residual c+a xⁿ−b x+e x² by solving for opposite endpoint and interior extrema. It also checks the registered fixed quartet separately. Only the subsequent inequalities carry the conclusion.

At the lower edge h of each [reported band](continuous.txt) an admissible pair stays within .006 kg/m³. For unrestricted speeds the derivative changes sign in each of two disjoint brackets. Its strict convexity or concavity follows from the constant nonzero sign of the third derivative of the residual, so there are no other interior extrema. Interval evaluations include both brackets and endpoints. For d=rh with 0≤r≤1, keep a fixed, replace b by (1−r)a+rb and scale c,e by r. All coefficients remain admissible. The difference from r times the original residual is bounded by 120·.56·h²r(1−r)/2 using linear interpolation in d, since x^.99 log²(x) ≤ 4/(.99² exp(2)) < .56. This error fits within .006(1−r). Thus no design can guarantee detection below the unrestricted band.

At the upper edge a fixed signed contrast gives a strict lower bound after charging all nuisance coefficients at their worst box endpoints. The weighted power sum has positive directional derivative there, exceeding .56 times the remaining departure through .01 times the absolute weight sum. The same second derivative estimate ensures the contrast remains sufficient throughout. The printed interior targets differ slightly by sign. No single optimal quartet for both signs is asserted.

| Direction | All speeds, transition bracket | Fixed quartet |
|---|---|---|
| n below one | .0047819–.0047824 | .0048301–.0048306 |
| n above one | .0048037–.0048042 | .0048511–.0048516 |

The investigator checked the argument and suggested explicitly retaining the absolute weight sum. Computations use mpmath interval arithmetic with decimal inputs. These numerical bounds concern the specified model. The discrepancy control in the [note](draft.md) shows how small deviations from that model can dominate the design gain.
