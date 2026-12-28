"""Illustrative threshold masks and registered finite and limiting outcomes."""
import csv
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import Circle,Rectangle
from direct import area
from window import prediction
import numpy as np

fig=plt.figure(figsize=(11,6),layout='constrained')
gs=fig.add_gridspec(2,2,width_ratios=(1,1.32))
for j,phase in enumerate((0,.5)):
    ax=fig.add_subplot(gs[j,0])
    x,y=np.meshgrid(np.arange(-10,11)+phase,np.arange(-6,7))
    ok=area(x-4.45,y,4)+area(x+4.45,y,4)>=.5
    for u,v in zip(x[ok],y[ok]):
        ax.add_patch(Rectangle((u-.5,v-.5),1,1,facecolor='#166069',ec='white',lw=.5))
    for u in (-4.45,4.45):
        ax.add_patch(Circle((u,0),4,fill=False,ec='#ef862a',lw=1.8))
    ax.set(xlim=(-9,9),ylim=(-5,5),aspect='equal')
    ax.set_axis_off()
    ax.set_title(['A   Aligned centers • two components','B   Half-pixel shift • one component'][j],loc='left')
ax=fig.add_subplot(gs[:,1])
with open('finite.csv') as f:
    rows=[r for r in csv.DictReader(f) if r['case']=='oblique' and r['R']=='2048']
T=np.linspace(-2,2,801)
ax.plot(T,[prediction(.08,5,t) for t in T],color='#166069',lw=2,label='Large-radius limit')
ax.scatter([float(r['tau']) for r in rows],[(float(r['inner_lo'])+float(r['outer_hi']))/2 for r in rows],
          s=48,color='#b44012',zorder=3,label='R = 2,048 • bounds midpoint')
ax.annotate('Nearby direction (7, 5)',xy=(-1.2,.805),xytext=(-1.95,.58),arrowprops=dict(arrowstyle='->'))
ax.set(xlim=(-2.12,2.12),ylim=(0,1.08),xlabel='Scaled angular offset τ',ylabel='False merger probability')
ax.set_title('C   Deviations near direction (4, 3)',loc='left')
ax.spines[['top','right']].set_visible(False)
ax.grid(axis='y',alpha=.22)
ax.legend(loc='lower center',frameon=False)
fig.savefig('figure.png',dpi=145)
