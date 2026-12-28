"""Illustrate primary example and m=2 stability diagnostics."""
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from optics import H

def rows(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))
r=next(r for r in rows('meters') if r['s']=='0.8' and r['mm']=='0')
cuts=[0]+[float(r['c'+str(i)]) for i in (1,2,3)]+[float(H)]
fig,axs=plt.subplots(1,3,figsize=(12,4.2),layout='constrained',
                     gridspec_kw={'width_ratios':[.82,1.15,1.15]})
teal,red,dark='#006864','#bc4d21','#27384a'
ax=axs[0]
for k in range(2):
    for j,(lo,hi) in enumerate(zip(cuts,cuts[1:])):
        ax.add_patch(Rectangle((k+.1,lo),.8,hi-lo,color='#ffdb87' if j%2==k else dark))
    ax.add_patch(Rectangle((k+.1,0),.8,cuts[-1],fill=False,edgecolor=dark))
ax.set(xlim=(0,2),ylim=(0,cuts[-1]),xticks=[.5,1.5],xticklabels=['A','B'],yticks=cuts,
       yticklabels=[f'{v:.3f}' for v in cuts],ylabel='Height above sill (m)')
ax.set_title('Open bands in gold',loc='left')
ax=axs[1]
r=[r for r in rows('eyes') if r['d']=='0.5' and r['mm']=='0']
s=np.array([float(z['s']) for z in r])
for key,color,label in [('low',teal,'0.30 m'),('high',red,'0.65 m')]:
    for var,style,typ in [('V','o-','Illuminance'),('O','s--','Solid angle')]:
        ax.plot(s,[100*float(z[var+'_'+key]) for z in r],style,c=color,ms=4,label=typ+' · '+label)
ax.axhline(0,c=dark,lw=.9)
ax.axhspan(-3,3,color='#eaeef2',zorder=-1)
ax.set(xlabel='First meter distance s (m)',ylabel='A − B (% of full opening)')
ax.set_title('Eye 0.50 m from wall',loc='left')
ax.legend(loc='upper left',fontsize=8,frameon=False)
ax=axs[2]
for label,a,c in [('Flush','0.0',teal),('Lower','0.3',red)]:
    data=[z for z in rows('observer') if z['m']=='2' and z['a']==a and z['type']=='vertical' and z['e']=='0.3']
    ax.loglog([float(z['delta']) for z in data],[float(z['D']) for z in data],'o-',ms=5,color=c,label=label)
ax.set(xlabel='Largest meter gap Δ',ylabel='Vertical illuminance gap')
ax.set_title('Narrow alternating bands',loc='left')
ax.legend(frameon=False)
ax.grid(alpha=.22)
for ax in axs:
    ax.spines[['top','right']].set_visible(False)
fig.savefig('figure.png',dpi=175)
