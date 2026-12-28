"""Compare fixed exposure ratios using common fresh phases."""
import csv,random
from collections import Counter
import experiment as grid
import numpy as np

rng=random.Random(971025)
counts=Counter()
for row in csv.DictReader(open('inputs.csv')):
    case={k:float(v) for k,v in row.items()}
    case.update(phi=rng.random(),psi=rng.random())
    j,n=int(case['j']),int(case['n'])
    for name,alpha in [('4/5',.8),('1/9',1/9),('2/9',2/9),('4/9',4/9)]:
        for model,factor in [('normalized',1),('fixed',alpha/.8)]:
            a=grid.clean_rows(dict(case,gain2=case['gain2']*factor),alpha)
            grid.identity(a,j,n+j/256,case['T']/case['d'],alpha)
            for bits in (10,12,16):
                L=2**bits-1
                _,out=grid.lists(np.rint(a*L)/L,.5/L,alpha)
                for method in ('harmonic','joint'):
                    assert n in out[method]
                    for subset in ('all',str(n)):
                        counts[model,name,bits,subset,method]+=int(len(out[method])==1)
with open('schedules.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['gain','ratio','bits','order','harmonic','joint'])
    for key in sorted({k[:-1] for k in counts}):
        row=[*key,counts[key+('harmonic',)],counts[key+('joint',)]]
        w.writerow(row)
        if key[-1]=='all':print(*row)
