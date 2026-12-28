"""Separate observed temperature changes from synthetic localization tests."""
import os
os.environ.setdefault('MPLCONFIGDIR','/tmp/n3-mpl')
os.environ.setdefault('XDG_CACHE_HOME','/tmp/n3-mpl')
from evaluate import read,assess
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

rows=read('events1')
a,b=[np.array([float(assess(r)[3])/9 for r in rows if r['kind']==k]) for k in ('rain','dry')]
metrics={r['metric']:r for r in read('statistics')}
fig,(l,r)=plt.subplots(1,2,figsize=(9,4.6))
fig.subplots_adjust(left=.09,right=.97,wspace=.38,top=.84,bottom=.18)
lim=[min(a.min(),b.min())-.2,max(a.max(),b.max())+.2]
l.plot(lim,lim,'--',lw=1,c='#6d747c')
l.scatter(b,a,s=17,c='#125f70',alpha=.76)
l.set(xlim=lim,ylim=lim,xlabel='Dry window change (°C)',ylabel='Rain window change (°C)')
l.set_title('Observed changes\n98 matched pairs',loc='left')
for method,col,lab,off in [('change','#125f70','Change',-.005),('post','#9e421e','Post only',.005)]:
    vals=[metrics[f'{method}_rain_{x}_all_channels'] for x in ['0.15','0.30','0.60']]
    y,lo,hi=[np.array([100*float(row[k]) for row in vals]) for k in ['value','lower','upper']]
    r.errorbar(np.array([.15,.30,.60])+off,y,yerr=[y-lo,hi-y],color=col,fmt='o-',label=lab,capsize=3)
r.set(ylim=(65,104),xticks=[.15,.30,.60],xlabel='Injected cooling (°C)',ylabel='Correct localization (%)')
r.legend(frameon=False,loc='lower right')
r.set_title('Simulated faults\nAll three channels tested at rain onset',loc='left',fontsize=11)
for ax in (l,r):ax.spines[['top','right']].set_visible(False)
fig.savefig('challenge.png',dpi=155)
