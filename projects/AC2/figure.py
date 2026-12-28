"""Show the effect of reversal and the information in a third event."""
from fractions import Fraction
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
x=[-4,-2,0,2,4]
pairs=np.full((5,5),np.nan)
with open('inputs.csv') as raw,open('margins.csv') as out:
    for r,t in zip(csv.DictReader(raw),csv.DictReader(out),strict=True):
        assert r['id']==t['id']
        if r['signs']=='1 -1':
            p,m=map(int,r['contrasts'].split())
            pairs[x.index(m),x.index(p)]=float(Fraction(t['main']))
        if r['signs']=='1 1 -1' and r['contrasts']=='-4 4 0':
            triple=float(Fraction(t['main']))
assert np.isfinite(pairs).all()
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
a.imshow(pairs,origin='lower',cmap='Blues',vmin=0,vmax=.32)
for i,row in enumerate(pairs):
    for j,v in enumerate(row):
        a.text(j,i,f'{v:.3f}',ha='center',va='center',color='white' if v>.2 else '#172738')
a.set(xticks=range(5),yticks=range(5),xticklabels=x,yticklabels=x,xlabel='Contrast at positive trigger (°)',ylabel='Contrast at negative trigger (°)')
a.set_title('A   One reversal',loc='left')
b.barh(['A and B','A and C','B and C','All three'],[0,pairs[2,0],pairs[2,4],triple],color=['#798797']*3+['#1c587c'])
b.axvline(.2,color='#bb4c2a',linestyle='--')
b.text(.197,.1,'Error budget',ha='right',color='#bb4c2a')
b.set(xlim=(0,.31),xlabel='Minimum error for ambiguity (°)')
b.set_title('B   A third trigger resolves the ambiguity',loc='left')
b.spines[['top','right']].set_visible(False)
b.text(.30,.46,'A    positive, −4°\nB    positive, +4°\nC    negative, 0°',va='center',transform=b.transAxes)
fig.savefig('figure.png',dpi=160)
