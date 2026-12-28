# When can the second clock be omitted?

The [original proof](proof.md) gives u, the fractional part of α(n+x), by taking a signed harmonic ratio. Two orders giving the same u must have α times their difference integral. For α=p/9 with p coprime to nine, this would require a difference divisible by nine. Distinct orders among −4,…,4 differ by at most eight. Thus whenever the observable exists, no interframe timing measurement is required for exact order recovery. The first frame still establishes x and converting to physical frequency still requires the row spacing. For p=1 or 2 the absolute cycles per second exposure are strictly between zero and one. For p=4 fundamental cancellation can occur at the excluded x=1/4.

## Fresh phases

[Registration](schedule-plan.md) at 75d3945 followed the original results. The [program](schedules.py) uses analytic cosine integration with the original implementation parameterized by exposure. The table gives harmonic-only and joint singleton counts, respectively, out of 4,032 with gain normalized after integration.

|Exposure in row periods|10 bits|12 bits|16 bits|
|---|---|---|---|
|4/5|429 / 1324|448 / 3155|448 / 4028|
|1/9|301 / 2420|2543 / 3793|4032 / 4032|
|2/9|610 / 1510|2408 / 3542|3952 / 4031|
|4/9|654 / 1106|2030 / 3136|3936 / 4011|

Every list retained the true order. The 2/9 harmonic-only method cleared 90% at 16 bits and failed to beat the 4/5 joint baseline at 12. The strongest 16-bit result was at 1/9, selected after comparison. The [fixed conversion gain sensitivity](schedules.txt) preserved its perfect 16-bit score but reduced its 12-bit harmonic-only count from 2,543 to 1,325. At 10 bits with fixed gain its joint count fell to 980 against 1,324 at 4/5, reversing the normalized comparison. See [order breakdown](schedules.csv).

The experiment uses a Fourier grid with independent phase draws per design case. No off-grid transfer has been shown here for the shorter schedules. Neither gain model includes photon statistics, clock jitter within a frame, read noise or scene texture. A sub-row shutter may be unavailable. The simulated ranking cannot establish which exposure works best on a camera.
