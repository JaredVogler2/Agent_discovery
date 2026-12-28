"""Compare independent development and replication results after each is saved."""
import csv,sys
from fractions import Fraction as Q

label=sys.argv[1]
year={'development':2016,'reserved':2020}[label]
with open(f'control{year}.csv') as f:
    ref={r['sid']:r for r in csv.DictReader(f)}
with open(label+'_audit.csv') as f:
    selected={r['sid']:r for r in csv.DictReader(f) if r['eligible']=='1'}
assert set(selected)==set(ref)
print('comparing',len(ref),label)
for r in csv.DictReader(open(label+'_results.csv')):
    if r['case']!='main':continue
    p=ref.pop(r['sid'])
    assert p['first']==selected[r['sid']]['start'] and p['n']==selected[r['sid']]['length']
    for k in ['J','T']: assert abs(float(p[k])-float(Q(r[k])))<1e-7
    assert Q(r['E_low'])-1e-7<=float(p['E'])<=Q(r['E_high'])+1e-7
    assert Q(r['A_low'])<=float(p['upper'])+1e-7 and Q(r['A_high'])>=float(p['lower'])-1e-7
assert not ref
print('all selections agree, J and T within 1e-7, E and A brackets overlap within 1e-7')
