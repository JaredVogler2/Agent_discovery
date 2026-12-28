# Cycle 2 • What survives aggregation?

[Home](README.md) · [Index](index.csv) · [Log](LOG.md) · [Questions](JARED_REVIEW.md)

The second cycle screened twelve additional questions. Ranks within each cycle use the sum of four 1–5 scores, with judgment for ties. The three shortlisted routes were investigated concurrently. D1 and E1 survived independent AI review under explicit models. The notes are drafts awaiting human review. Priority is unresolved. Neither study involved a patent application, external submission or physical prototype.

## D1 · Cyclic survey summaries

[Manuscript and figure](projects/D1/manuscript.md) · [Scouting D1–D4 and sources](projects/D1/notes.md) · [Protocol](projects/D1/protocol.md) · [Review](projects/D1/review.md)

Run `sh projects/D1/reproduce.sh` from the root. [Enumeration](projects/D1/enumerate.py) generates [raw.csv](projects/D1/raw.csv). Each row gives n surveys, G pooled labels, space-separated ordered richness vector r, and minimum gains with closure (cycle) and without closure (path). These optima can come from different assignments. [Analysis](projects/D1/analyze.py) produces [stratified results](projects/D1/results.txt). [Labeled optimization](projects/D1/verify.py) checks every pair. [Checksums](projects/D1/SHA256SUMS).

## E1 · Recovering interpolation lengths

[Manuscript and figure](projects/E1/manuscript.md) · [Scouting E1–E4](projects/E1/notes.md) · [Additional sources](projects/E1/adjacent.md) · [Protocol and correction](projects/E1/protocol.md) · [Review](projects/E1/review.md)

Run `sh projects/E1/reproduce.sh`. [Phase impulses](projects/E1/phase.py) generate [raw.csv](projects/E1/raw.csv). Blocks are space-separated time steps between retained phases. The mode is white for circular starts and unit white increments, ordinary for nonwrapping starts and white increments, or ma for circular starts with unit white innovations plus half the preceding innovation. m counts steps in each adjacent average. Loss is the exact reduction in expected total squared contrast of sums. [Projection replication](projects/E1/replicate.py) checks every row. [Inversion and collision search](projects/E1/inverse.py) produce [results](projects/E1/results.txt), including the two 60-step curves. [Post hoc checks](projects/E1/sensitivity.py) give [rounding and padding results](projects/E1/sensitivity.txt). [Checksums](projects/E1/SHA256SUMS).

## F1 · Wet-day counts

[Scouting F1–F4](projects/F1/scout.md) · [Prior work and algebra](projects/F1/sources.md). The short-window case follows closely from existing autocorrelation theory. Longer windows remain open. No empirical claims were tested on this route.

## Provenance

Run scripts in a clean Linux checkout. Tested with CPython 3.12.14, standard library only, POSIX shell, sed and sha256sum. Both scripts regenerate tracked output files, run the separate review calculation and verify SHA-256 hashes. All evidence is generated exactly from the stated finite domains. No downloads, random seeds or third-party data are required. No license was added or rights presumed. Linked sources retain their applicable terms. The results are exact mathematical tests, with no survey or instrument observations. AI agents from the same model family provided separate checks. These checks have no standing as journal peer review.
