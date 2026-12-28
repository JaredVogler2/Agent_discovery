"""Compare rounded independent least-squares checks at r=2."""
import csv
import numpy as np
with open('mechanics.csv') as f:
    primary={(r['cell'],r['family'],float(r['e']),float(r['k'])):
             np.array([float(r[k]) for k in ['energy','force','rotation']])
             for r in csv.DictReader(f) if (r['p'],r['q'])==('2','1')}
assert len(primary)==64
diff=[]
with open('independent.csv') as f:
    for r in csv.DictReader(f):
        d={'rows':'row','cols':'column'}[r['axis']]
        val=primary.pop((r['cell'],d,float(r['e']),float(r['k'])))
        diff.append(abs(val-np.array([float(r[k]) for k in ['energy','derivative','rotation']])))
assert not primary and np.max(diff)<1e-9
print(len(diff),'cases. Maximum absolute energy, derivative, rotation discrepancy')
print(' '.join(format(x,'.4g') for x in np.max(diff,axis=0)))
