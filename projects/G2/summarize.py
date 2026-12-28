"""Summarize G2 outputs and make prespecified checks."""
from collections import Counter
from math import gcd, lcm
import gzip
import csv

counts = Counter()
transitions = Counter()
examples = {}
stress = []
with gzip.open('evidence.csv.gz', 'rt') as f:
    rows = csv.reader(f)
    next(rows)
    for row in rows:
        W, mask, p, q, i, j, d, e = map(int, row[:8])
        out, pred, simple = row[8:]
        if out != pred:
            counts['disagreement'] += 1
        if W == 7:
            stress.append((W, mask, p, q, i, j, d, e, out))
            print('Stress', row, 'grouped', 2*(p+q), 'direct pairs', 2*lcm(p,q))
            continue
        idx = (W, mask, p, q, i, j, d, e)
        counts[e, out] += 1
        counts['total'] += 1
        if mask == (1 << W)-1 and e < p:
            counts['full'] += 1
            counts['full failure'] += out != 'D'
        if out == 'A' and p//gcd(p,W) != q//gcd(q,W):
            counts['unequal reduced'] += 1
        if simple == '1' and out == 'D':
            counts['simple false positive'] += 1
            examples.setdefault('simple', idx)
        if e == 1:
            ref = out
            last = idx[:-1]
        else:
            if idx[:-1] != last:
                raise ValueError('wrong order')
            transitions[e, ref, out] += 1
            if (ref, out) in [('A','D'),('D','A')]:
                starts = [w for w in range(W) if mask >> w & 1]
                clean = min(b-a for a,b in zip(starts,starts[1:]+[W+starts[0]])) >= e
                if clean:
                    counts['nonoverlap '+ref+out] += 1
                    examples.setdefault('nonoverlap '+ref+out, idx)
                    if len(starts) >= 2 and e < p:
                        examples.setdefault('multiple '+ref+out, idx)
for k in ['disagreement', 'unequal reduced', 'full failure']:
    print(k, counts[k])
print(counts)
for e in (2,3):
    print('e =',e,'rows and columns D F A')
    for x in 'DFA':
        print(*(transitions[e,x,y] for y in 'DFA'))
for k,v in examples.items():
    print(k,v)

expected = sum((2**W-1)*p*q*min(2,p-1)*min(3,p)
               for W in range(2,7) for p in range(2,9) for q in range(p+1,10))
assert counts['total'] == expected == 549780
assert stress == [(7,9,1009,1013,0,0,2,3,'D')]
assert counts['disagreement'] == 0
assert counts['full'] > 0 and counts['full failure'] == 0
assert counts['simple false positive'] > 0
for x,y in [('A','D'), ('D','A')]:
    assert sum(transitions[e,x,y] for e in (2,3)) > 0
    assert counts['nonoverlap '+x+y] > 0
assert counts['unequal reduced'] == 0
