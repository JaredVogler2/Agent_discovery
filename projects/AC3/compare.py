import csv
import numpy as np
with open('grid.csv') as f:
    grid=list(csv.DictReader(f))
data={(float(z['h']),round(float(z['q']),5)):np.array([float(z[k]) for k in ('V','P')])
      for z in grid if float(z['X'])==.60 and float(z['spm'])==30 and float(z['d'])==.4}
assert len(data)==153
with open('independent.csv') as f:
    diff=[np.abs(data.pop((a,b))-[v,p]) for a,b,v,p in np.loadtxt(f,delimiter=',',skiprows=1)]
print(len(diff),'pairs',np.max(diff,axis=0))
assert not data and np.max(diff)<1e-6
ratio=[float(z['ratio_upper']) for z in grid]
high=[z for z,r in zip(grid,ratio) if r>1+np.sqrt(2)]
print(len(high),'unresolved comparisons',len(set(z['id'] for z in high)),'cells')
print('max node ratio',max(float(z['max_node'])/float(z['min_node']) for z in grid))
print('argmin counts')
from collections import Counter
with open('cells.csv') as f:
    print(Counter((z['qV'],z['qA']) for z in csv.DictReader(f)))
