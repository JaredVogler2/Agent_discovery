"""Check raw minima by dynamic programming on labeled species, Python 3.9+."""
import csv
from itertools import product
from pathlib import Path


def optima(g):
    """Compute all n=3..6 results in one pass, using every labeled subset."""
    subsets = range(1 << g)
    full = (1 << g) - 1
    sizes = [bin(s).count('1') for s in subsets]
    transitions = [[(s, sizes[s & ~old], sizes[s]) for s in subsets]
                   for old in subsets]
    answers = {}
    # Fix the first survey for each run. Given the union, last survey and
    # richness prefix, all continuations (including closure) cost the same
    # extra amount, so retaining only the cheapest prefix is exact.
    for first in subsets:
        states = {(first, first, (sizes[first],)): 0}
        for n in range(2, 7):
            updated = {}
            for (union, last, prefix), cost in states.items():
                for survey, gain, richness in transitions[last]:
                    key = union | survey, survey, prefix + (richness,)
                    candidate = cost + gain
                    if candidate < updated.get(key, n*g + 1):
                        updated[key] = candidate
            states = updated
            if n < 3:
                continue
            for (union, last, counts), cost in states.items():
                if union != full:
                    continue
                cycle, path = answers.get(counts, (n*g + 1, n*g + 1))
                answers[counts] = (min(cycle, cost + sizes[first & ~last]),
                                   min(path, cost))
    return answers


def main():
    recorded = {g: {} for g in range(5)}
    with Path(__file__).with_name('raw.csv').open(newline='') as handle:
        for row in csv.DictReader(handle):
            n, g = int(row['n']), int(row['G'])
            counts = tuple(map(int, row['r'].split()))
            if len(counts) != n or g not in recorded or counts in recorded[g]:
                raise ValueError('Invalid or duplicate record', row)
            recorded[g][counts] = (int(row['cycle']), int(row['path']))

    total = 0
    for g, observed in recorded.items():
        required = {r for n in range(3, 7) for r in product(range(g+1), repeat=n)
                    if sum(r) >= g}
        computed = optima(g)
        for name, data in [('CSV', observed), ('DP', computed)]:
            if required != data.keys():
                raise ValueError('Coverage mismatch', name, g,
                                 next(iter(required ^ data.keys())))
        for counts, pair in observed.items():
            if pair != computed[counts]:
                raise ValueError('Optima mismatch', g, counts, pair, computed[counts])
        total += len(required)
    print(f'Labeled subset DP verified all {total} cycle and path pairs.')


if __name__ == '__main__':
    main()
