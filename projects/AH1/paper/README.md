# Delaying successive forward extrema on interval-constrained chains

[Paper PDF](AH1_IPL.pdf) · [LaTeX source](AH1_IPL.tex) · [Internal review and revisions](review.md) · [AH1 study](../README.md)

**Research draft for Information Processing Letters, 30 December 2026.** No submission or external peer review. The byline is open. The [contribution record](../../../JARED_REVIEW.md) separates the human request from AI research and writing.

## Why the join matters

Imagine drawing a trail through a row of vertical bars. At each bar you can choose a height inside the bar, but the trail can rise or fall by only a limited amount in one step. Draw the beginning so the first climb happens as late as possible. Separately, draw the ending so the next drop happens as late as possible. The pieces may be too far apart to join.

The paper identifies exactly which heights let the two pieces meet. When the directions alternate, one trail reaches every latest possible detection together. When directions repeat, delaying the first detection can cost you a later one. To compute the dates in priority order, the algorithm carries just the upper limit on the next height and whether that limit can be reached. Section 4 shows how allowing a single tie can make a later detection disappear.

This helps answer questions about uncertain measurements. The [original example](../blocks-plan.md) concerns air temperature at different heights. A second transition can be guaranteed even though no fixed triple of positions works for every admissible temperature profile. The paper treats the mathematical problem. It makes no new claim about the weather.

## What to scrutinize

- **Theorem 2** identifies exactly when the specified running-minimum test works for every admissible chain. Decreasing right ends can break it even with singleton boxes.
- **Theorems 3 and 4** describe every possible exit at a latest first hit and show how to compute the next search's upper limit with its inclusion bit. The committed prefix keeps its hits under every feasible continuation.
- **Corollary 5** recovers the alternating case in the [December 28 conjecture](../blocks-plan.md). Reversal turns a reachable lower endpoint into an attained upper endpoint.
- **Theorem 6** constructs an optimal trajectory even if signs repeat. The witness uses an integer perturbation coefficient in addition to the constant term. The inclusion bit alone suffices for computing the report.

The [graph comparison](../benchmark/flooding.md) and [publication assessment](../benchmark/editorial.md) explain why earlier one-stage and width-one results matter. The candidate contribution is the explicit boundary calculation and its use across changing stages. Priority is unresolved.

## Build the paper

Run from this directory with pdfLaTeX and the packages listed in the source. The bibliography is inline. A full TeX Live installation with Latin Modern fonts suffices. These commands keep auxiliary files outside the repository.

```sh
out=$(mktemp -d)
export TZ=UTC SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1
for pass in 1 2 3
do
    pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$out" AH1_IPL.tex || exit 1
done
echo "$out/AH1_IPL.pdf"
```

The archived seven-page A4 PDF was built with pdfTeX 1.40.26. Other engines, fonts or package versions can change the bytes and pagination. This draft uses the standard LaTeX article class. The [journal scope](https://shop.elsevier.com/journals/information-processing-letters/0020-0190) generally limits papers to nine printed pages. Publisher pagination is separate. The full [Guide for Authors](https://www.sciencedirect.com/journal/information-processing-letters/publish/guide-for-authors) was inaccessible during drafting. Format, authorship, AI disclosure and eligibility need human review before any submission.

## Reproduce the checks

From this directory in a repository checkout, use CPython 3.12 with assertions enabled. Tested on 3.12.16, standard library only. Keep the sibling [exact oracle](../review/stress/check.py) in place.

```sh
set -e
sha256sum -c SHA256SUMS
python3 -B examples.py
out=$(mktemp -d)
python3 -B verify_forward.py > "$out/actual.json"
cmp forward_results.json "$out/actual.json"
```

[forward.py](forward.py) implements Algorithm 1 on integer inputs with rational output. Its pairs store the coefficient of epsilon with the opposite sign to the paper's nonnegative m. The implementation validates all stage data and builds full arrays, so the general O(Kn) bound applies. The faster bound for bounded look-ahead assumes promised inputs, on-demand access and implicit trailing infinities. The driver stores only finite hit indices. The first missing entry and all later ones stand for positive infinity.

[examples.py](examples.py) checks the hand examples separately. [verify_forward.py](verify_forward.py) adapts the existing real-valued enumeration to varying window ends and replays every witness against the original constraints. The [committed plan](https://github.com/JaredVogler2/Agent_discovery/commit/8f549b26b4d1c008111fa60f9aff296d00b7e058) fixed the schedule generator before the reported run. The [result file](forward_results.json) gives seeds and counts.

| Quantity | Count |
| --- | ---: |
| Cases with a matching optimum and valid witness | 5,000 / 5,000 |
| Distinct reports counted separately within each case, then summed | 65,470 |
| Cases with variable window widths | 4,596 |
| Alternating schedules checked against all coordinate maxima | 726 |
| Schedules with at least one repeated neighboring sign | 4,274 |
| Optimal reports with two or more finite hits | 752 |
| Optimal reports with all stages finite | 176 |
| Cases admitting fewer hits than the lexicographic optimum | 11 |
| Returned trajectories containing a noninteger value | 2,358 |

The categories overlap. These are generated examples, with some reused base chains. The 5,000 cases check the implementation. The universal claims rest on the proofs.
