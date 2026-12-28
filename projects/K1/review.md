# K1 independent review • 2026-12-28 UTC

I used only the prospective protocol and inputs.csv.gz, with the clarification of the end-of-hour convention. Run `python3 -B review_check.py` here. This is a separate AI implementation from the same model family.

The independent fit first removes the four harmonic projections from centered time. Over 168 equally spaced hours these projections are mutually orthogonal and orthogonal to the intercept. The coefficient on this residualized time gives the fitted linear effect. I remove that effect from each measured series, then compute the four Fourier projections. For the joint shift I subtract the projection of the clock column on the diffusion column, then fit its residual directly. All timestamps match the previous-hour interpretation. The maximum ideal shift error was below 9×10⁻¹⁶ hours.

For 5 to 10 cm and the original amplitude floor I obtained eight calibrated stations and 91 eligible wet weeks. Each station contributes equal weight regardless of count. The checker's methods appear in table order.

|Method|MAE in hours|Accuracy|Zero-shift false alarm rate|Paired MAE in hours|
|---|---:|---:|---:|---:|
|Joint|0.52467|0.68864|0.47433|0.11261|
|Phase only|0.85202|0.61389|0.56875|0.06436|
|Daily phase|0.94784|0.60139|0.59375|0.04335|
|Daily phase minus attenuation|0.43406|0.73333|0.40446|0.05788|
|Phase difference across frequencies|1.34823|0.51900|0.66563|0.41417|

The joint MAE improvement over phase only survives every single-station exclusion. The joint minus phase difference ranges from −0.389 to −0.243 hours. The joint estimator nevertheless loses on that metric in Illinois, Nebraska and Texas, and does not reach 80% aggregate accuracy. The simpler daily phase minus attenuation method does better on the primary metric. Recovering an added shift after subtracting the unaltered estimate reverses the joint advantage, suggesting that naturally varying baseline offsets drive much of the primary comparison. A 47% false alarm rate on zero-shift wet records is problematic for operational clock screening.

The stricter threshold retained seven stations and 78 wet weeks at 5 to 10 cm, with joint MAE 0.50324 and accuracy 73.31%. At 10 to 20 cm the original threshold retained six stations and 73 wet weeks, with 0.47698 hours and 79.15%. The stricter deeper subset passed 80% descriptively, with only four stations. The test set changes with depth and threshold. At the original deeper threshold both dry and rainy-without-rise strata reverse the MAE advantage. These are sensitivity results.

A one-hour temperature shift is a controlled perturbation. It cannot verify actual clocks or identify the mechanisms of residual changes. The unchanged mask and dry calibration avoid selecting injections based on success, but real weather, unmeasured vertical moisture profiles, correlated calibration noise and phase wrapping remain important limitations. I did not independently retrieve NOAA records or verify sensor metadata.
