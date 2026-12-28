"""Test protocol and print exact extrema."""
import csv
from fractions import Fraction as F
from collections import defaultdict

errors = defaultdict(list)
examples = {}
with open('raw.csv') as f:
    for row in csv.DictReader(f):
        n, m, mask, a2, wrap, filled, complete = map(int, row.values())
        g = mask.bit_count()
        p = (mask & ((mask >> 2) | (mask << (n-2)))).bit_count()
        ratio = F(filled, complete)
        rival = 1 + F((3*m-6)*g, 2*m*n)
        predicted = rival + F((m-3)*p, 2*m*n)
        primary = n < 24
        key = ('main', m) if primary else ('extra', a2)
        if primary:
            assert complete == 32*m*n and ratio == predicted
            if n == 17 and mask in (5, 17):
                examples[m, p] = ratio
        errors[key].append((abs(ratio-predicted), abs(ratio-rival)))
for key, values in sorted(errors.items()):
    peak, rival_peak = map(max, zip(*values))
    if key[0] == 'extra':
        assert peak > 0
    print(key, len(values), 'max error', peak, 'gap-only', rival_peak,
          'formula misses', sum(bool(e) for e, _ in values),
          'gap-only misses', sum(bool(e) for _, e in values))
for m in (2, 3, 4):
    delta = examples[m, 1] - examples[m, 0]
    assert delta == F(m-3, 34*m)
    print(m, 'separate', examples[m, 0], 'shared', examples[m, 1], 'difference', delta)
