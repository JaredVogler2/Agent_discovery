"""Post-result independent numerical checks of every directional certificate."""
import csv
from itertools import permutations
from collections import Counter
import numpy as np

def read(filename):
    with open(filename+'.csv') as f:
        for row in csv.DictReader(f):
            yield (int(row['scene']),int(row['anisotropic'])),row

z=np.exp(1j*np.pi*np.arange(24)/12)
basis=np.column_stack((z.real,z.imag,(z*z).real,(z*z).imag))
samples=dict(read('ellipse_raw'))
assert len(samples)==3200
totals=Counter()
for key,r in read('certificates'):
    v=samples.pop(key)
    t=np.array(list(map(int,v['seconds'].split())))
    def apart(i,j):
        return max(t[i],t[i+12])+40<min(t[j],t[j+12])
    opposite=any(apart(i,j) for i,j in permutations(range(12),2))
    assert opposite==int(r['antipodal'])
    pairs=t[:,None]+40<t[None,:]
    bad=int(r['harmonic'])
    assert bad in (0,1)
    if not bad:
        h=basis@(np.array(list(map(int,r['witness'].split())))/1e12)
        assert np.all((h[:,None]+1e-8<h[None,:])[pairs])
    else:
        edges=[list(map(int,e.split('-'))) for e in r['witness'].split()]
        assert all(pairs[i,j] for i,j in edges)
        A=np.array([list(basis[j]-basis[i])+[1] for i,j in edges]).T
        b=np.array([0,0,0,0,1])
        w=np.linalg.lstsq(A,b,rcond=None)[0]
        assert min(w)>=-1e-9 and max(abs(A@w-b))<1e-9
    assert int(r['union'])==bool(opposite or bad)
    totals[key[1],int(v['sources']),bad,int(opposite)]+=1
assert not samples
for k in sorted(totals):print(*k,totals[k])

