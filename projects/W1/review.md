# Independent grid audit

The lead received the parameter table before the investigator's scores. A [second implementation](independent.py) integrates by differencing complex exponentials and retains both halves of the Fourier spectrum to handle second harmonics above the folding frequency. It recomputes the 16-bit lists without added tolerance. All true orders survive. The [counts](independent.txt) agree for all four comparisons. Signing the harmonic relation increases the joint singleton count by 176 on this grid. Thousands of these cases share the same row frequency. They are deterministic test cases, not independent camera observations.

For timing separation, the only distinct order pairs remaining after exact exposure matching differ by five. The signed frequencies then have opposite signs and the sum of their absolute values is five. Their nominal clock phases differ by half a turn modulo one. Independent clock changes of magnitude at most δ can close this gap by at most 5δ, which gives the strict boundary 0.1. This argument assumes stationary illumination. Amplitude or phase drift between the frames and row timing variations within a frame need separate tests.

## Continuous transfer

An [independent recomputation](rounding.py) applied the invalid peak rounding shortcut on the 512-row inputs before seeing the continuous scores. All 16-bit peaks were within one bin. Even so, forcing the bin to be exact rejected the true order in [974 cases](rounding.txt). In the investigator's [full table](continuous.txt) that shortcut even returned a wrong singleton in 73 cases. The interval algorithm preserved truth across both depths and returned a singleton in 1,151 of 1,152 at 16 bits. The latter result depends on the guard bands, rectangular exposures and harmonic cap.

In reviewing the code, centering the rows rotates both fundamental coefficients equally and rotates the second harmonics by twice that phase. Thus the two tests retain their meaning. Within each guarded component the fractional exposure has no wrap. The derivative of the nominal timing term plus exposure correction in cycles per unit x is 1000.5 + (0.8−1)/2 = 1000.4, matching the interval inflation. The archived hulls can contain holes. Coverage of the actual box union is checked during generation.

## Repeat literature check, 2026-12-28 UTC

Separate Crossref bibliographic search, six titles per query. Queries were “rolling shutter light flicker frequency detection exposure time phase aliasing harmonic ambiguity”, “rolling shutter demodulation light frequency aliasing multiple exposure optical camera communication undersampling” and “light flicker frequency rolling shutter exposure phase detection harmonics banding artifact camera sensor”.

[High-frequency signal detection](https://doi.org/10.1117/12.2529458) directly overlaps the application. Crossref supplied no abstract, so method overlap remains open. The abstract for [signal clock and exposure estimation](https://doi.org/10.1364/OE.458538) describes learning an estimator for transmitter clock and camera exposure in communication links. Here the exposure ratio is specified and we bound the possible harmonic orders. Neither a title search nor a difference in application establishes priority. The clean replay of both simulations passed at 0736783 using one OpenBLAS thread.
