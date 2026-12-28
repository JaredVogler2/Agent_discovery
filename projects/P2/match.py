import csv
def scores(file):
    with open(file) as f:
        return {(r['query'],r['template']):tuple(float(r[k]) for k in ('fixed','shared','independent'))
                for r in csv.DictReader(f) if r.get('scenario','primary')=='primary'}
a,b=scores('game.csv'),scores('pairs.csv')
assert a.keys()==b.keys() and len(a)==144
err=max(abs(x-y) for k in a for x,y in zip(a[k],b[k]))
assert err<1e-7
print('maximum discrepancy',err)
for panel in (a,b):
    added=[]
    for (q,v),(_,s,i) in panel.items():
        threshold=panel[q,q][1]
        if q!=v and i<=threshold-1e-6 and s>=threshold+1e-6:
            added.append((q,v))
    print('added',added)
    assert not added
