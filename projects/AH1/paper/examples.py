"""Exact checks for the examples in AH1_IPL.tex. Run with assertions enabled."""
from fractions import Fraction

from forward import solve
from verify_forward import check_case, oracle, replay


def chain(box, cap, ends, tests):
    stages = [(s, q or (0,)*len(box), ends, strict) for s, q, strict in tests]
    return box, [(-cap, cap)]*(len(box)-1), stages, 0, len(ends)-1


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    rise, fall = (1, None, True), (-1, None, True)

    # Section 1. One admissible prefix and one admissible suffix can fail to join.
    joined = chain([(0, 0), (0, 1), (1, 2), (2, 2), (1, 1)], 1,
                   (1, 2, 3, 4), [rise, fall])
    assert check_case(joined)[0] == (1, 3)
    left, right = (0, 0, 1, 2, 1), (0, 1, 2, 2, 1)
    assert replay(left, *joined) == (1, 3)
    assert replay(right, *joined) == (0, 3)
    assert replay(right, joined[0], joined[1], joined[2][1:], 2, 3) == (3,)
    assert right[2] - left[1] > joined[1][1][1]

    # Clamping the previous value to the next box fails at width two.
    wide = chain([(0, 0), (1, 1), (0, 1), (2, 2), (2, 2)], 2, (2, 3, 4), [rise])
    assert check_case(wide)[0] == (2,)
    assert replay((0, 1, 1, 2, 2), *wide) == (0,)
    assert replay((0, 1, 0, 2, 2), *wide) == (2,)

    # Theorem 2. A drop of the right end defeats the rule for both tie policies.
    x = (0, 2, 1, -1)
    ends = (3, 2)
    for strict in [False, True]:
        bad = chain([(t, t) for t in x], 3, ends, [(1, None, strict)])
        assert replay(x, *bad) == ()
        assert set(oracle.enumerate_reports(*bad)[0]) == {()}
        assert min(x[:1]) > min(x[1:4]) and min(x[:2]) < x[2]
        try:
            solve(*bad)
        except ValueError as exc:
            assert "nondecreasing" in str(exc)
        else:
            raise AssertionError("Accepted decreasing window ends")

    # Sections 4 and 5. Omitted report entries stand for positive infinity.
    boxes = [(0, 0), (-1, 1), (1, 3), (2, 2)]
    shifted = (1, (0, 1, 0, 0), True)
    weak = chain(boxes, 2, (1, 2, 3), [(1, None, False), shifted])
    strict = chain(boxes, 2, (1, 2, 3), [rise, shifted])
    eps = Fraction(1, 5)
    assert check_case(weak)[:2] == ((1, 2), (0, -eps, 2-eps, 2))
    assert check_case(strict)[:2] == ((1,), (0, 0, 2, 2))
    assert replay((0, -1, 1, 2), *weak) == (1, 2)
    assert replay((0, 1, 2, 2), *weak) == (0,)
    assert replay((0, -1, 1, 2), *strict) == (1, 2)
    print("All manuscript examples passed.")


if __name__ == "__main__":
    main()
