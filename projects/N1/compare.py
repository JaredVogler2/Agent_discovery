"""Cross-check primary outcomes, and totals for the follow-up."""
from simulate import ROOT
import csv
from collections import Counter,defaultdict

def read(name):
    with (ROOT/name).open() as fp:
        return list(csv.DictReader(fp))

check={(int(r['angle']),int(r['delay']),r['stress']=='True',int(r['width'])):
       tuple(int(r[k]) for k in ['n','multiple','excess','runs']) for r in read('lead_counts.csv')}
for s in read('summary.csv'):
    assert check.pop(tuple(int(s[k]) for k in ['separation','delay','anisotropic','width']))==tuple(
        int(s[k]) for k in ['n','detected','over','runs'])
assert not check
print('All primary stratum comparisons match independent counts')
transfer=defaultdict(Counter)
for s in read('ellipse_summary.csv'):
    transfer[int(s['anisotropic']),int(s['sources']),s['method']].update(
        {k:int(s[k]) for k in ('n','reject','unresolved','union_only','method_only')})
for k,c in sorted(transfer.items()):
    print(k,*[c[x] for x in ('n','reject','unresolved','union_only','method_only')])
