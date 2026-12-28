"""Check selected host mixtures against the two candidate classes."""
from game import channels,game,data
import numpy as np
import csv
with open('transfer-reflectance.csv') as f:
    additions={r['class']:np.array([float(r[str(i)]) for i in channels]) for r in csv.DictReader(f)}
host=data['query','Diopside'][channels-2094]
print('class,percent,shared_margin,independent_margin')
for label,y1 in additions.items():
    for j in range(41):
        y=(1-j/100)*host+j/100*y1
        scores=[]
        for name in ('Actinolite','Diopside'):
            x=data['template',name][channels[:,None]-2094+np.arange(-6,7)].T
            options=[(row,row) for row in x]
            scores.append([min(game(y,options[k:k+2]) for k in range(12)),
                           game(y,[(x.min(axis=0),x.max(axis=0))])])
        print(label,j,*(f'{s:.9f}' for s in np.subtract(*scores)),sep=',')
