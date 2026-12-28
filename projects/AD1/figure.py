"""Render the continuous follow-up profiles by the triangular smoothing CDF."""
import csv
from fractions import Fraction
from collections import defaultdict
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def cdf(v):
    z=np.clip(v/.25,-1,1)
    return np.where(z<0,(z+1)**2/2,1-(1-z)**2/2)

profiles=defaultdict(dict)
with open('curves.csv') as f:
    for r in csv.DictReader(f):
        profiles[int(r['world']),int(r['q'])][int(r['position'])]=float(Fraction(r['mass']))
fig,axes=plt.subplots(1,3,figsize=(10.6,3.5),layout='constrained')
for q,ax,limit in zip([2,3,4],axes,[10,13,16]):
    x=np.linspace(-limit,limit,1601)
    for i,c,ls in [(0,'#09685c','-'),(1,'#be4821','--')]:
        law=profiles[i,q]
        density=sum(p*(cdf(x-k+.5)-cdf(x-k-.5)) for k,p in law.items())
        assert np.all(np.diff(density[800:])<1e-12)
        ax.plot(x,density,color=c,label=['Δ = +1','Δ = −1'][i],ls=ls,lw=2)
    ax.set_title(f'Family {"B" if q==3 else "A"}  ·  q = {q}  ·  breadth {1/law[0]:g}',fontsize=11)
    ax.set_xlim(-limit,limit)
    ax.set_ylim(-.002,.108)
    ax.spines[['top','right']].set_visible(False)
    ax.set_xlabel('Displacement')
axes[0].set_ylabel('Normalized intensity')
axes[-1].legend(loc='upper right',frameon=False)
fig.savefig('figure.png',dpi=160)
