import csv
from fractions import Fraction as Q
with open('cases.csv') as f:
    exact = {(r['triad'],r['family'],int(r['value'])):(Q(r['D']),Q(r['zero']))
             for r in csv.DictReader(f) if r['epsilon']=='0.0025'}
diff = []
with open('independent.csv') as f:
    for row in csv.DictReader(f):
        pair = exact.pop((row['triad'],row['addition'].replace('known','exact'),int(float(row['value']))))
        diff.append(tuple(abs(a-Q(row[b])) for a,b in zip(pair,['max_MPa','zero_MPa'])))
assert not exact and len(diff)==140
print('maximum absolute differences on',len(diff),'pairs of diameters')
for values in zip(*diff):
    print(float(max(values)))
    assert max(values)<=Q('1e-6')
