"""Check independent phase calls by all registered keys."""
import csv
from collections import Counter

def load(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))

ref={}
for r in load('independent'):
    key=(r['year'],r['mode'],r['a'],r['b'],r['minute'])
    assert key not in ref
    ref[key]=int(r['possible']),int(r['forced'])
print('independent phase comparisons',len(ref))
counts=Counter()
main={}
rows=load('results')
for r in rows:
    key=(r['year'],r['model'],r['first'],r['second'],r['minute'])
    possible=max(int(r['pos_possible']),int(r['neg_possible']))
    forced=abs(int(r['forced']))
    assert ref.pop(key)==(possible,forced)
    if r['model']=='main' and r['loss_increment']:
        main[key[:1]+key[2:]]=r
assert not ref
print('newly forced phases',len(main),'pair-years',len({k[:-1] for k in main}))
for r in rows:
    key=r['year'],r['first'],r['second'],r['minute']
    if key not in main:continue
    counts[r['model']]+=int(r['forced']==main[key]['forced'])
print('same orientation retained',dict(counts))
for y in ('2024','2025'):
    group=[r for r in load('coverage') if r['eligible']=='1' and r['year']==y]
    print(y,'eligible stations',len(group),'unrestricted gaps',sum(int(r['total'])-int(r['valid']) for r in group),
          'ambiguous',sum(int(r['unknown']) for r in group),'twice cap',sum(int(r['unknown_twice']) for r in group))
