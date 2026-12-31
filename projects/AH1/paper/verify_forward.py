"""Execute the fixed 5,000-case plan in verification-plan.md.

Run python3 -B verify_forward.py in the paper directory. Standard library only.
"""
import importlib.util
import json
from collections import Counter
from math import inf
from pathlib import Path
from random import Random

from forward import solve

ORACLE = Path(__file__).resolve().parents[1] / "review" / "stress" / "check.py"
spec = importlib.util.spec_from_file_location("stress_check", ORACLE)
oracle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(oracle)
fixed_branches = oracle.branches
SEED = 73191
COUNT = 5000


def variable_branches(d, i, stage):
    """Only adapt the window width. Keep the original real feasibility oracle."""
    s, q, ends, strict = stage
    return fixed_branches(d, i, (s, q, ends[i]-i, strict))


oracle.branches = variable_branches


def cases():
    rng = Random(SEED)
    for box, steps, old, start, end in oracle.random_cases(COUNT):
        n = len(box)
        stages = []
        for s, q, _, strict in old:
            flip = rng.choice((-1, 1))
            previous = 0
            ends = []
            for i in range(end+1):
                previous = rng.randint(max(i+1, previous), min(n-1, i+5))
                ends.append(previous)
            stages.append((s*flip, tuple(c*flip for c in q), tuple(ends), strict))
        yield box, steps, stages, start, end


def replay(t, box, steps, stages, start, end):
    """Check the original physical constraints and compare window entries directly."""
    assert len(t) == len(box)
    assert all(lo <= x <= hi for x, (lo, hi) in zip(t, box))
    assert all(lo <= y-x <= hi for x, y, (lo, hi) in zip(t, t[1:], steps))
    hits = []
    for i in range(start, end+1):
        if len(hits) == len(stages):
            break
        s, q, ends, strict = stages[len(hits)]
        here = s*t[i] + q[i]
        later = [s*t[j] + q[j] for j in range(i+1, ends[i]+1)]
        if all(here < x if strict else here <= x for x in later):
            hits.append(i)
    return tuple(hits)


def alternating(stages):
    return all(a[0] != b[0] for a, b in zip(stages, stages[1:]))


def check_case(args):
    stages = args[2]
    predicted, witness = solve(*args)
    assert replay(witness, *args) == predicted, (predicted, witness)
    outcomes, _ = oracle.enumerate_reports(*args)
    reports = set(outcomes)

    def pad(report):
        return report + (inf,)*(len(stages)-len(report))

    assert pad(predicted) == max(map(pad, reports)), (predicted, reports)
    if alternating(stages):
        coordinate_max = tuple(map(max, zip(*map(pad, reports))))
        assert pad(predicted) == coordinate_max, (predicted, coordinate_max)
    return predicted, witness, reports


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    totals = Counter()
    for number, args in enumerate(cases(), 1):
        stages = args[2]
        try:
            hits, witness, reports = check_case(args)
        except Exception:
            print(f"Failure at case {number} (one-based): {args!r}")
            raise
        totals["instances"] += 1
        totals["attainable_reports"] += len(reports)
        totals["alternating_signs"] += alternating(stages)
        totals["same_sign_neighbors"] += not alternating(stages)
        totals["variable_width"] += any(
            len({e-i for i, e in enumerate(ends)}) > 1 for _, _, ends, _ in stages)
        totals["two_or_more_hits"] += len(hits) >= 2
        totals["all_stages_hit"] += len(hits) == len(stages)
        totals["fractional_witness"] += any(x.denominator > 1 for x in witness)
        totals["shorter_report_possible"] += any(len(r) < len(hits) for r in reports)
    assert totals["instances"] == COUNT
    print(json.dumps({"case_seed": oracle.SEED, "schedule_seed": SEED,
                      "counts": totals, "mismatches": 0},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
