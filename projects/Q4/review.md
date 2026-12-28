# Independent interval and counting check

The lead worked from the registered synthetic equations before reading the main counts. Use inclination in radians. For 0≤t≤33 the drifting rate stays within [13.49,15.51], giving j<0.023 and j′<0.004 by the 7/3 power. Thus 13.46<u<15.58 and 0.979<w<1.026. Integrating these bounds shows 27<T<33. Write R=w(T)/u(T), between 0.0628 and 0.077. Differentiating the moving endpoint gives

    L_p = ∫₀ᵀ (w_p − R u_p) dt.

For a change of initial motion the integrand is c j′ − R(1+(4c²−1)j′), between −0.083 and −0.058. For B it is the same expression times t/30. For inclination the absolute integrand is at most 0.023(1+4R), since |8c sin i|≤4.

Consequently rounding both parameters changes the starting L by less than 0.90×10⁻⁶ turns, using 33(0.083×5×10⁻⁹ + 0.023×1.308×π/3600000). Each encoding sweeps down by more than 0.058×27²×2×10⁻⁶/60 = 1.4094×10⁻⁶ turns over the primary B band. The intervals must overlap. Thus no pass band can contain one entire interval while missing the other. The two encodings can reach the shared L at different B.

The [independent calculation](independent.py) fixes L at each endpoint of the pass band and iterates the integrated J₂ contribution to recover n and elapsed time. It uses four-point Gaussian quadrature and ordinary floating point. Convert to half-open integer intervals by taking ceilings, checking distance to lattice points. Subtract the other encoding's union of possible passes from one encoding's guaranteed passes, then reverse roles. This is a numerical audit, with high-precision boundary checks left to the main implementation.

[Counts](independent.txt) are losses then gains after rounding. At zero drift there are 499 losses and 494 gains for joint rounding, falling to 355 and 364 over the narrow band. Motion alone gives no robust changes over the narrow band. The lattice intentionally stresses decimal boundaries and does not estimate a population rate.
