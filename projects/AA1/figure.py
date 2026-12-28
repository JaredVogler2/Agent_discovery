"""Illustrate thresholds and the continuous-speed ambiguity witness."""
import csv
import numpy as np
import matplotlib.pyplot as plt
from fractions import Fraction as F
rows=list(csv.DictReader(open('bounds.csv')))
fig,(a,b)=plt.subplots(1,2,figsize=(10.1,3.8),layout='constrained')
for model,design,label,color,ls in [('primary','grid','225 targets','#434554',':'),
             ('primary','fixed','Fixed four','#006352','-'),('primary','even','Even four','#ba440d','--'),
             ('discrepancy','fixed','Fixed four + discrepancy','#6d47b7','-.')]:
    data=[r for r in rows if r['model']==model and r['design']==design and 1000<int(r['n1000'])<=1020]
    a.plot([0]+[int(r['n1000'])-1000 for r in data],[0]+[float(r['upper'])*1000 for r in data],
           color=color,label=label,ls=ls,lw=2)
a.axhline(6,ls='--',lw=.8,color='black')
a.set(title='Thickening alternatives',xlabel='Exponent increase (thousandths)',ylabel='Minimum separation (g/m³)',ylim=(-.7,36),xlim=(0,20))
a.legend(frameon=False,loc='upper left',fontsize=8)
r=next(r for r in rows if r['design']=='grid' and r['n1000']=='1004')
c,A,D,e=[float(F(r[k])) for k in ('rho_diff','alt_scale','null_scale','inertia_diff')]
x=np.linspace(.125,1,501)
f=lambda x:1000*(c+A*x**1.004-D*x+e*x*x)
b.axhspan(-6,6,color='#e2f3ef')
b.plot(x,f(x),color='#006352')
z=np.array([.125,.3125,.75,1.])
b.scatter(z,f(z),color='#ba440d',label='Four fixed speeds',zorder=4)
for v in (-6,6):b.axhline(v,color='black',ls='--',lw=.8)
b.set(title='An ambiguous pair at n = 1.004',xlabel='Normalized speed',ylabel='Signed difference (g/m³)',ylim=(-7,7),xlim=(.1,1.025))
b.legend(frameon=False,fontsize=9,loc='center left')
for ax in (a,b):ax.spines[['top','right']].set_visible(False)
fig.savefig('contrast.png',dpi=160)
