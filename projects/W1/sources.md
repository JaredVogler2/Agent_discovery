# W1 source record

Search date 2026-12-28 UTC. Crossref query.title used the top seven records per query, DataCite up to eight, arXiv up to ten and GitHub the first repository page. Most results were metadata or abstracts. These are limited searches and cannot establish priority. No third-party measurements, code or figures enter the experiment. All generated inputs, including phases and clock corners, are local simulation parameters.

## Closest comparisons

- Fan and Wang, [Simulation data for exposure-bracketed flicker metrology with a phase-locked rolling shutter](https://doi.org/10.6084/m9.figshare.35202178), deposited 3 December 2026. [Metadata](https://api.figshare.com/v2/articles/35202178) and [ZIP](https://ndownloader.figshare.com/files/72165520) retrieved. Read README and design fields only. Their six synthetic 192×48 strips have 21 μs row time, brackets drawn from millisecond durations, explicit dithers and an 80–1250 Hz fitting grid below the row Nyquist rate. Unknown modulation and bracket selection are direct overlaps. W1 uses two frames, goes beyond the row Nyquist rate, and asks when an entire alias order can be excluded despite independent gains and timing uncertainty. The API license field was empty and no files are redistributed.
- [Exploiting camera rolling shutter to detect high frequency signals](https://doi.org/10.1117/12.2529458). The [OpenAlex abstract](https://api.openalex.org/works/https://doi.org/10.1117/12.2529458) describes multiple frames and Lomb–Scargle inference beyond a global shutter frame Nyquist limit. It does not establish identification beyond the row sampling limit. The [rolling shutter fringe-marker work](https://doi.org/10.1109/JSEN.2026.3743907) uses rows to increase effective sampling of vibration. [Dual-shutter optical vibration sensing](https://doi.org/10.1109/TPAMI.2023.3344650) uses rolling and global shutters and speckle. These abstracts were inspected via OpenAlex DOI records after a Crossref DOI lookup returned 429.
- [Illumination flicker correction and frequency classification](https://doi.org/10.1117/12.709555) addresses the same device class with AC-driven sources. [Optical camera communication images](https://api.figshare.com/v2/articles/19153166) vary exposure and symbol durations. Neither is used as a calibrated two-harmonic truth set.
- [Bispectral closure in Doppler metrology](https://doi.org/10.1364/OL.613987) explicitly uses initial-angle-independent inter-harmonic phase correlations. The cancellation itself is established. Here its normalized signed amplitude under two rectangular averages gives a fractional-cycle cosine. [Periodic nonuniform sampling](https://doi.org/10.1109/ICASSP.2007.367132) also precedes the timing strategy. [Off-grid fundamental frequency estimation](https://doi.org/10.1109/TASLP.2017.2775800) and [bounded-error interval methods](https://doi.org/10.1007/978-3-7908-1823-9_3) are adjacent methods, found as title records. We claim no general method for subspace fitting, interval subdivision or frequency folding.
- [Android CaptureResult](https://developer.android.com/reference/android/hardware/camera2/CaptureResult) defines SENSOR_TIMESTAMP at first-row exposure start, SENSOR_ROLLING_SHUTTER_SKEW through one past the last active row, and SENSOR_EXPOSURE_TIME as the actual duration subject to hardware rounding and exposure control. Metadata availability supplies no guarantee of fractional-line exposure support or of our clock tolerances.

## Search before the tests

[Crossref](https://api.crossref.org/works) title queries

- rolling shutter frequency ambiguity aliasing multi exposure time flicker measurement illumination estimation light
- camera exposure time alias removal frequency vibration undersampling shutter attenuation dual exposure de-aliasing
- flicker frequency estimation rolling shutter lighting multiple exposures harmonics LED camera banding anti flicker
- exposure-bracketed flicker metrology phase-locked rolling shutter
- rolling shutter illumination alias rejection vibration sensing varying exposure time
- rolling shutter camera flicker modulation depth alias exposure bracketed LED phase locked
- shutter speed camera alias frequency estimation unknown illumination flicker frequency harmonics phase amplitude

[arXiv](https://export.arxiv.org/api/query) all-field searches `"rolling shutter" AND "flicker"` (timeout then success), `"rolling shutter" AND "aliasing"`, `"exposure" AND "flicker metrology"`, `"rolling shutter" AND "phase" AND "alias"`. [Bricker to BRACE](https://arxiv.org/abs/2606.29845) uses bracketed raw frames for restoration. [Frame rate confounding](https://arxiv.org/abs/2610.20549) motivates explicit clock accounting. [Readout geometry under clock uncertainty](https://arxiv.org/abs/2611.10774) treats velocity estimation.

[GitHub](https://api.github.com/search/repositories) `"rolling shutter" "flicker"`, `"flicker metrology"` and `"rolling shutter" "aliasing" "frequency"` led to [Flicker Lab](https://github.com/srikanthvodnala21/flicker-lab) simulation, [Flicker Suppressor](https://github.com/GianSegugio/flicker_suppressor) restoration and [rolling shutter testing](https://github.com/PointsInFocus/rolling-shutter-test-processer) from known pulses. Read the project descriptions and READMEs. The last README used master after main returned 404.

[DataCite](https://api.datacite.org/dois) `titles.title:"rolling shutter" AND "flicker"` found the Fan–Wang material. Queries `"exposure-bracketed flicker"` and `"flicker" AND "phase-locked" AND "modulation-depth"` timed out. Google Patents xhr `"rolling shutter" "frequency" "multiple exposure times" "flicker"`, `"illumination frequency" "exposure times" "aliasing" "camera"` and `"time aliasing" "exposure time" "harmonics" "flicker"` returned 503.

## Rechecks against the formulas, simulations and alternatives

Crossref title queries

- bispectral phase invariant gain harmonic identification phase closure frequency alias sampling
- alias cancellation different sample rates nonuniform sampling multichannel subnyquist periodic signals phase
- frequency ambiguity camera shutter speed undersampling intrinsic amplitude aliasing exposure time frequency detector
- dual exposure harmonic alias frequency camera flicker measurement closure rolling shutter phase ambiguity
- phase closure bispectrum harmonic measurement rolling shutter aliasing dual exposure
- interval frequency estimation bounded error deterministic sinusoidal parameter estimation subspace Dirichlet kernel frequency estimation off grid
- effects camera exposure time optical camera communication flicker harmonics frequency rolling shutter
- exposure ratio multiple shutter speeds alias frequency estimation sensor sampling lights flicker second harmonic

Further Crossref query.bibliographic `Fan Wang flicker phase locked rolling shutter exposure bracketed modulation depth alias` (ten records) did not resolve a companion paper. OpenAlex search queries `"rolling shutter" AND "flicker" AND "exposure" AND "aliasing"`, `"bispectral" AND "rolling shutter" AND "harmonic"`, `"exposure-bracketed" AND "rolling shutter" AND "flicker"` returned 429.

- arXiv `"rolling shutter" AND "harmonics"`, `"bispectrum" AND "aliasing" AND "frequency"`, `"rolling shutter" AND "illumination" AND "frequency"` identified [ENF forensics](https://arxiv.org/abs/1903.09889). Frequency inference in such scenes can involve a different set of harmonics from this two-line model.
- DataCite `titles.title:"flicker" AND "exposure"` timed out, `titles.title:"rolling shutter" AND "aliasing"` empty, `titles.title:"rolling shutter" AND "frequency"` included the earlier communication data and [vibration extraction](https://doi.org/10.20381/ruor-4939).
- GitHub `"rolling shutter" "harmonics"` identified [a camera simulation plugin](https://github.com/Xovium-Tech/gz-gstreamer-realistic-camera-plugin) at repository metadata level.
- [Google Patents](https://patents.google.com/) xhr `"rolling shutter" "aliasing" "flicker detection"`, `"light source frequency" "harmonic" "exposure time" "flicker"`, `"rolling shutter" "flicker frequency" "alias" "phase"`, `"flicker frequency" "rolling shutter" "harmonics" "exposure"`, `"frequency detection" "aliasing" "camera" "exposure times"` and ordinary search `rolling shutter illumination alias` returned 503. Justia Patents and FreePatentsOnline `rolling shutter flicker frequency`, EPO OPS `ta="rolling shutter" and ta="flicker"` and PATENTSCOPE `EN_ALLTXT:("rolling shutter" AND "flicker frequency")` returned 403. No patent landscape assessment is possible from these attempts.

The limited comparison leaves a candidate contribution in the specific signed cosine identity, the exposure schedules and clock bounds, and the associated bounded-error lists. It cannot rule out independent derivations or patent claims. For separate screening by the project lead see [review](review.md).
