"""Illustration from the registered synthetic crossings."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fractions import Fraction
from math import log2

with open('endpoints.csv') as f: rows=list(csv.DictReader(f))
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.65),layout='constrained')
for ax in (a,b):
    ax.spines[['right','top']].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#d8e1ec')
colors=['#b64017','#596778','#107368','#375990']
for h,col in zip(('-1/2','0','1/64','1/2'),colors):
    a.plot(range(1,9),[log2(4-3*float(Fraction(h))*2**(-i)) for i in range(1,9)],
           '-o',ms=4,label='h = '+h,color=col)
a.set(title='A   Crossing delays',xlabel='Anchor time t',ylabel='Matched delay s − t')
a.legend(ncol=2,fontsize=8,frameon=False,loc='upper right')
b.axvline(1,ls=':',color='#596778')
for i,n in enumerate((32,128,1024)):
    for j,band in enumerate((0,1)):
        [r]=[r for r in rows if r['ticks']==str(n) and r['h']=='1/64'
             and r['gain_band']==str(band) and r['anchor_radius_ticks']=='0']
        y=2-i+.11*(1-2*j)
        b.plot([float(r['left']),float(r['right'])],[y,y],'-|',lw=2,ms=8,
               color=colors[3] if band else colors[2],markeredgewidth=1.8,
               label=(('Gain band' if band else 'Exact gain') if i==0 else None))
b.set_yticks([2,1,0],['32','128','1024'])
b.set(title='B   Weak nonlinearity, h = 1/64',xlabel='Compatible rate λ / log(2)',
      ylabel='Ticks per time unit',ylim=(-.65,2.5))
b.legend(ncol=2,fontsize=8,frameon=False,loc='lower right')
fig.savefig('crossings.png',dpi=180)
