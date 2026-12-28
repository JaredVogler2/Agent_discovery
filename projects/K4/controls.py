"""Inject only jitter into a steady single star, then recover a zero fitted signal."""
from pathlib import Path
import numpy as np
import json,csv

geometry=json.loads(Path('geometry.json').read_text())
with np.load('responses.npz') as archive:
    errors=[]
    for i,g in enumerate(geometry):
        z=archive['q'+str(i)]
        n=len(g['xy'])
        U=np.linalg.qr(np.column_stack([np.ones(n),g['xy']]))[0]
        for B in (U,np.eye(n)):
            op=np.einsum('pa,...pc->...ac',B,z)
            # One star, a steady light source whose image moves in both directions.
            shifts=np.array([0,.0003,-.0002])
            signal=op@shifts
            fitted=(np.linalg.pinv(op)@signal[...,None])[...,0]
            errors.append(np.max(abs(fitted-shifts)))
print('Largest single-source coefficient error',max(errors))
assert max(errors)<1e-10
with open('scores.csv') as f:
    rows=[r for r in csv.DictReader(f) if r['d']=='0.25' and r['model']=='prf']
for k in ('011442793','008462852'):
    for frac in ('0.2','0.5'):
        data=[r for r in rows if r['set']==k and r['f']==frac]
        print(k,frac)
        for col in ('m_L','m_reverse','m_known','p_L','p_reverse','p_independent'):
            print(col,*np.percentile([float(r[col]) for r in data],[0,50,100]))
