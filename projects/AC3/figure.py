import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
import numpy as np
import csv

with open('grid.csv') as f:
    records=[z for z in csv.DictReader(f) if z['id']=='99']
q,v,p,a=np.array([[float(z[k]) for k in ('q','V','P','A')] for z in records]).T
fig,axs=plt.subplots(1,3,figsize=(11.8,3.7),layout='constrained')
teal,red,navy='#006864','#b3431a','#324476'
ax=axs[0]
ax.plot(q,100*(p-1),color=teal,label='Drag power above baseline')
ax.plot(q,300*v,'--',color=red,label='Three times speed variance')
ax.set_ylabel('Normalized excess (%)')
ax.set_xlabel('Delay (cycles)')
ax.set_title('Cell 99 · Hull speed',loc='left')
ax.legend(frameon=False,fontsize=8)
ax=axs[1]
ax.plot(q,a,color=navy)
j=np.argmin(a)
ax.scatter(q[[j,-1]],a[[j,-1]],color=[red,teal],zorder=3)
for i,offset,label in [(j,(0,40),'Min. variance'),(-1,(-3,34),'Min. drag work')]:
    ax.annotate(label,(q[i],a[i]),xytext=offset,textcoords='offset points',
                ha='center' if i==j else 'right',fontsize=8,arrowprops=dict(arrowstyle='-',color='gray'))
ax.set_title('Cell 99 · Acceleration',loc='left')
ax.set_xlabel('Delay (cycles)')
ax.set_ylabel('Acceleration variance (m²/s⁴)')
ax=axs[2]
with open('extension.txt') as f:
    d,zv,zp,shift,c=np.array([list(map(float,l.split()[:5])) for l in list(f)[2:6]]).T
ax.plot(d,c,'o-',color=teal)
ax.axhline(3/512,color=red,ls='--',label='Predicted limit 3/512')
ax.set_title('Constructed motion',loc='left')
ax.set_xlabel('Perturbation amplitude δ')
ax.set_ylabel('Normalized penalty / δ⁴')
ax.set_ylim(.00573,.00588)
ax.set_xticks([0,.02,.04,.06,.08])
ax.legend(loc='lower left',frameon=False,fontsize=8)
for ax in axs:
    ax.grid(axis='y',alpha=.2)
    ax.spines[['top','right']].set_visible(False)
fig.savefig('figure.png',dpi=170)
