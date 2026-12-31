"""Small exact check of the reduction to Driemel et al. (2013), Lemma 10.
No AH1 imports. Python 3.10+ standard library. See novelty.md for the argument.
"""
from itertools import combinations_with_replacement, product
from operator import lt, le
import json

N = 5


def graph(width):
    return [set(j for j in range(N) if 0 < abs(j-i) <= width) for i in range(N)]


def subsets(width, neighbors):
    # A subset contributing to any deadline must lie in [0, N-width-1].
    for bits in range(1, 1 << (N-width)):
        inside = {i for i in range(N) if bits & (1 << i)}
        outside = set().union(*(neighbors[i] for i in inside)) - inside
        yield inside, outside


def first_plateau(values, candidates, neighbors):
    # Connected, equal height and strictly lower than all outside neighbors.
    for inside, outside in candidates:
        if len({values[i] for i in inside}) != 1:
            continue
        todo = [min(inside)]
        seen = set(todo)
        while todo:
            for j in (neighbors[todo.pop()] & inside) - seen:
                seen.add(j)
                todo.append(j)
        if seen == inside and values[min(inside)] < min(values[j] for j in outside):
            return max(inside)
    return None


def first_barrier(low, high, candidates):
    # The earliest possible right edge among ALL sets satisfying condition (i).
    # Inclusion-minimizing any such set cannot increase its rightmost vertex.
    for inside, outside in candidates:
        if min(high[i] for i in inside) < min(low[j] for j in outside):
            return max(inside)
    return None


def first_cut(low, high, width, cmp):
    return next((i for i in range(N-width)
                 if cmp(min(high[:i+1]), min(low[i+1:i+width+1]))), None)


def check():
    boxes = list(combinations_with_replacement(range(3), 2))
    count = hits = point_count = 0
    for width in range(1, N):
        neighbors = graph(width)
        candidates = sorted(subsets(width, neighbors), key=lambda item: max(item[0]))
        for values in product(range(3), repeat=N):
            direct = next((i for i in range(N-width)
                           if all(values[i] < values[j] for j in range(i+1,i+1+width))), None)
            assert direct == first_plateau(values, candidates, neighbors), (values, width)
            point_count += 1
        for bounds in product(boxes, repeat=N):
            low, high = zip(*bounds)
            for cmp in (lt, le):
                # Tilt by i/(N+1) only for a weak forward rule. Work in
                # integer numerators so unequal endpoint comparisons survive.
                shift = range(N) if cmp is le else [0]*N
                left = [(N+1)*x+h for x,h in zip(low,shift)]
                right = [(N+1)*x+h for x,h in zip(high,shift)]
                by_graph = first_barrier(left, right, candidates)
                by_cut = first_cut(low, high, width, cmp)
                assert by_graph == by_cut, (bounds, width, cmp, by_graph, by_cut)
                count += 1
                hits += int(by_graph is not None)
    return dict(widths=[1,2,3,4], vertices=N, strict_fixed_profiles_by_width=point_count,
                interval_cases=count, with_deadline=hits, without_deadline=count-hits,
                mismatches=0)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(json.dumps(check(), indent=2, sort_keys=True))
