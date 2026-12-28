# Held-out first pick contrast

The lead received the registered schedules before investigator results. The investigator indicated some numerical brackets touched a boundary while the unrestricted calculation was underway. The [independent script](predict.py) uses only the deterministic design and rational arithmetic. Run `python3 -B predict.py > predict.txt`.

Omit the first difference. The final station is observed twice against the reference. Fit its unique affine offset and evaluate it on the incoming edge day. Adding the measured edge difference gives one value of the preceding station's offset. Together with its individual reference reading this determines the next affine function. Repeat to predict the omitted reading. The script propagates coefficients of this prediction back to the raw differences. All interpolation coefficients and their complements are nonzero because all days are distinct. The raw predictions without the first difference form a square invertible map by this construction.

The held-out residual is therefore a linear functional vanishing on the nuisance space with coefficient −1 on the first difference. Divide its absolute value by the sum of the absolute coefficients to obtain the distance in maximum norm. The lower bound follows by the triangle inequality. Residuals proportional to the coefficient signs achieve it because the nuisance image has codimension one. This also shows why deleting any row removes the single identifying restriction.

The [results](predict.txt) match all extrema over 120, 5,040 and 362,880 permutations and verify the two geometric formulas and the factorial bound on every registered size, including the reflected calendars. This test does not assess bounded slopes or validate a velocity model.
