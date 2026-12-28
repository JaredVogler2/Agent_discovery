"""Match independent unprojected estimates by sequence id."""
from fractions import Fraction
import csv
columns=dict(main='main',known_q='q',known_d='width',drift='drift',extra='common',double='double',asymmetric='split')
with open('independent.csv') as f:
    ref={r['id']:r for r in csv.DictReader(f)}
errors={k:0. for k in columns}
with open('margins.csv') as f:
    for r in csv.DictReader(f):
        alt=ref.pop(r['id'])
        for key,target in columns.items():
            errors[key]=max(errors[key],abs(float(Fraction(r[key]))-float(alt[target])))
assert not ref and max(errors.values())<1e-8
print(errors)
