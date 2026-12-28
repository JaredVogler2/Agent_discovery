import csv
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
import numpy as np

with open('cases.csv') as f:
    data=list(csv.DictReader(f))
colors=['#026963','#ad4417']
fig,axs=plt.subplots(1,3,figsize=(11.8,3.9),layout='constrained')
for ax,key in zip(axs,['close','spread']):
    for family,label,color in zip(['extra','reference'],['Best fourth color','Best reference'],colors):
        eps=[.001,.0025,.005,.010]
        y=[min(float(r['D_decimal']) for r in data if r['triad']==key
               and r['family']==family and float(r['epsilon'])==e) for e in eps]
        ax.plot(range(4),y,'o-',label=label,color=color,lw=1.8)
    ax.set_xticks(range(4),['.001','.0025','.005','.010'])
    ax.set_title(key.capitalize()+' triad',loc='left')
    ax.set_xlabel('Error per reading (cycles)')
    ax.set_ylim(-.5,12)
    ax.axvspan(.82,1.18,color='#dce3ea',zorder=-1)
axs[0].set_ylabel('Largest stress gap (MPa)')
axs[0].legend(loc='upper left',frameon=False)
ax=axs[2]
L,H=450,650
z=L**-2+1/(L*H)+H**-2
m=np.sqrt(3/z)
def p(w):
    return 1/w-1/(z*w**3)
def residual(w):
    return (2*p(w)/(p(m)+p(L))-1)/2
w=np.linspace(L,H,400)
ax.plot(w,residual(w),color='#3c4272')
for wp in [L,m,H]:
    ax.scatter(wp,residual(wp),color='#3c4272',s=36,zorder=3)
    ax.axhline(residual(wp),color='#3c4272',ls=':',lw=.7)
ax.axvline(589.3,ls='--',color='gray',lw=1)
ax.text(587,-.009,'589.3',ha='right')
ax.set_xticks([450,m,589.3,650],['450','528.9','589.3','650'])
ax.set_xlabel('Wavelength (nm)')
ax.set_title('One fringe across 450–650 nm',loc='left')
ax.set_ylabel('Half residual (cycles)')
ax.set_ylim(-.016,.016)
for ax in axs:
    ax.spines[['right','top']].set_visible(False)
    ax.grid(axis='y',alpha=.18)
fig.savefig('figure.png',dpi=170)
