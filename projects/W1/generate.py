"""Synthetic designs only. Angles in turns, d and T in seconds."""
from itertools import product
import random,csv
rng=random.Random(41231)
with open('inputs.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['j','n','harm','gain1','gain2','ppm','shift','d','T','phi','psi'])
    for j,n,harm,(g1,g2),ppm,shift in product(range(8,121,4),range(-4,5),(.1,.4),
                 ((.15,.30),(.30,.15)),(-20,20),(-.03,.03)):
        if j==64:
            continue
        d=20e-6*(1+ppm*1e-6)
        T=20e-6*(1000.5+shift)
        out.writerow([j,n,harm,g1,g2,ppm,shift,d,T,rng.random(),rng.random()])
