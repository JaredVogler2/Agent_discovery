"""Generate fresh parameters for the preregistered off-grid transfer."""
import random,csv
from itertools import product
rng=random.Random(10024)
with open('continuous.csv','w') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['rep','x','n','harm','gain1','gain2','ppm','shift','d','T','phi','psi'])
    for rep,n,harm,(g1,g2),ppm,shift in product(range(8),range(-4,5),(.1,.4),
                 ((.15,.30),(.30,.15)),(-20,20),(-.03,.03)):
        x=rng.uniform(.06,.44)
        while not (x<=.23 or .27<=x<=.31 or .36<=x):
            x=rng.uniform(.06,.44)
        d=20e-6*(1+ppm*1e-6)
        T=20e-6*(1000.5+shift)
        out.writerow([rep,x,n,harm,g1,g2,ppm,shift,d,T,rng.random(),rng.random()])
