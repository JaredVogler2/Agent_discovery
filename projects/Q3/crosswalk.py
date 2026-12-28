from audit import save,ORDERS,js
import csv
from collections import defaultdict
with open('raw.csv') as f:rows=list(csv.DictReader(f))
table=[]
for area in sorted({r['area'] for r in rows}):
    matched=[r for r in rows if r['area']==area and r['order'] in ORDERS and r['root']]
    families=defaultdict(set)
    roots=defaultdict(set)
    for r in matched:
        families[r['family']].add(r['root'])
        roots[r['root']].add(r['family'])
    splits={f:sorted(g) for f,g in families.items() if len(g)>1}
    mergers={g:sorted(f) for g,f in roots.items() if len(f)>1}
    table.append([area,len(matched),len({r['code'] for r in matched}),len(families),len(roots),
                  len(splits),len(mergers),js(splits),js(mergers)])
save('crosswalk','area records codes families roots splits mergers split_map merger_map',table)
