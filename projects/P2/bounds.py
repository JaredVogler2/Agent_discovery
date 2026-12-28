"""Post-result diagnostic. Apply a transformed nuisance box directly and via inverse image."""
import csv
import numpy as np
import analyze
from transfer import labels, solve, reverse, host, library, grid

BASE = analyze.BOX


def scores(y):
    result = []
    for k in labels:
        records = solve(y,k)
        result.append([min(r['score'] for r in records[:-1]), records[-1]['score']])
    return np.array(result)


def main():
    with open('transfer-reflectance.csv') as f:
        rows = csv.reader(f)
        next(rows)
        salts = {r[1]:np.array(r[3:],dtype=float) for r in rows}
    salts.update(library['mix'])
    salts['Neutral']=np.full(313,.5)
    initial = scores(host)
    err = 0.
    with open('grid.csv') as g, open('bounds.csv','w') as f:
        out = csv.writer(f)
        out.writerow('contaminant alpha old new shared_D independent_D shared_A independent_A'.split())
        for row in csv.DictReader(g):
            name, t = row['contaminant'], float(row['alpha'])
            s = 1-t
            y = s*host+t*salts[name][grid-2094]
            equiv = s*scores((y-.5*t)/s)
            try:
                analyze.BOX = [(s*l+(.5*t if j==1 else 0.), s*u+(.5*t if j==1 else 0.))
                               for j,(l,u) in enumerate(BASE[:3])] + BASE[3:]
                direct = scores(y)
            finally:
                analyze.BOX = BASE
            err = max(err,np.max(abs(direct-equiv)))
            if name == 'Neutral':
                err = max(err,np.max(abs(direct-s*initial)))
                assert not reverse(direct)
            assert err <= 1e-6
            out.writerow([name,t,row['reversal'],int(reverse(direct)),*direct.ravel()])
    print('max discrepancy',err)
    with open('bounds.csv') as f:
        rows = list(csv.DictReader(f))
    for name in salts:
        pairs = [(int(r['old']),int(r['new'])) for r in rows if r['contaminant']==name]
        print(name,sum(a for a,b in pairs),sum(b for a,b in pairs),sum(a*b for a,b in pairs))


if __name__=='__main__':
    main()
