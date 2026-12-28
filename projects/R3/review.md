# Independent density check

The lead used the protocol and selected neighborhoods. The lead communicated the Endurance-18 result before the investigator ran the primary scoring script. The methods were already registered. The later two cruises were scored after the first result was committed. This is a separate implementation on common inputs and the same GSW library. It does not independently verify scan selection or underlying sensor calibration.

Use GSW 3.6.20 and run `python3 -B check_density.py 18 > review18.txt`, replacing 18 with 20 and 21 as appropriate. Columns give cast, edge count, baseline inversions, individually removable inversions, maximum jointly removable and minimum remaining over all edges. The program computes potential density using density at zero reference pressure, then tests breakpoints of piecewise linear contrasts at integer shifts and all threshold crossings. A tolerance of 10⁻¹² kg/m³ absorbs roundoff at equality.

[18](review18.txt), [20](review20.txt) and [21](review21.txt) agree on all primary counts. Across the 26 casts only one had two or more individually removable primary inversions. The absence of a conflict has little power to establish a universal delay explanation. A shift that removes an existing inversion can still introduce another, as seen in 20-008 and 21-011.
