"""Quantifier-gap jumps and closure errors in anonymous historical layouts."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

fig,(a,b)=plt.subplots(1,2,figsize=(10,4.2),layout='constrained')
blue='#006782'
red='#b64c22'
dark='#333f4c'
a.plot([0,30,60],[0,0,30],color=blue,lw=2.5)
a.plot([60,90],[0,0],color=blue,lw=2.5)
a.plot([60],[0],'o',mfc='white',mec=blue,mew=1.5,ms=7,zorder=3)
a.plot([60],[30],'o',color=blue,ms=7)
a.plot([60],[15],'D',color=red,ms=6)
a.annotate('Touching arcs',xy=(60,30),xytext=(24,31),arrowprops=dict(arrowstyle='->',color=dark))
a.annotate('Tiny jitter\nmean',xy=(60,15),xytext=(68,18),arrowprops=dict(arrowstyle='->',color=red),color=red)
a.set(xlim=(0,90),ylim=(-2,35),xticks=range(0,91,15),xlabel='Gap between axes (degrees)',
      ylabel='Contribution to G (degrees)',title='A    The jump at a 60° gap')
with open('metrics.csv') as src:
    rows=list(csv.DictReader(src))
with open('bounds.csv') as src:
    bounds=list(csv.DictReader(src))
for i,(subset,label) in enumerate([('primary','Contacts'),('no_contact','Finer value off contact'),('all','All deletions')]):
    vals=[float(x['mse']) for x in rows if x['subset']==subset][:3]
    vals.append(next(float(x['mse_mid']) for x in bounds if x['subset']==('a30' if i==0 else subset)))
    b.plot(range(4),vals,['o-','s--','^:'][i],color=[blue,red,dark][i],lw=2,ms=6,label=label)
b.set(xticks=range(4),xticklabels=['Rounded','Uniform\nbin','Tiny\njitter','Minimax'],xlim=(-.2,3.2),
      ylabel='Mean squared error (degrees²)',ylim=(0,870),title='B    Error in the deletion contrast')
b.legend(loc='upper right',frameon=False,fontsize=9)
for ax in (a,b):
    ax.spines[['right','top']].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='y',alpha=.18)
fig.savefig('figure.png',dpi=175)
