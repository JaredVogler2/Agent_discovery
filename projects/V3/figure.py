"""Compare the registered alarm and the follow-up restrictions."""
from prepare import read
import matplotlib.pyplot as plt
import numpy as np

qualified=[r for r in read('bounds') if r['screen']=='qualified']
fits=[r for r in read('constant') if r['period']=='all' and r['method']=='central']
colors=['#096965','#bf501d']
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,4.1),layout='constrained')
for j,label in enumerate(['Below threshold','Crude alarm']):
    data=[r for r in qualified if int(r['crude'])==j]
    a.scatter([100*(float(r['gross_rate'])/float(r['base'])-1) for r in data],
              [100*float(r['primary']) for r in data],label=label,color=colors[j],s=23,alpha=.85)
a.axvline(5,ls=':',lw=1,color='#444444')
a.axhline(0,ls='--',lw=1,color='#444444')
a.set(title='Monthly heat against the upper bound',
      xlabel='Gross heat rate vs. calibration mean (%)',ylabel='Adjusted heat vs. dispatch bound (%)')
a.legend(frameon=False,loc='lower right')
x=np.arange(len(fits))
for j,(key,label) in enumerate([('worst_local','Month-specific'),('tau','Shared across months')]):
    b.bar(x+.35*(j-.5),[100*float(r[key]) for r in fits],width=.33,color=colors[j],label=label)
b.axhline(2,ls='--',lw=1,color='#444444')
b.set(xticks=x,xticklabels=[r['plant'] for r in fits],title='Normal-hour residual constraints',
      xlabel='EIA plant ID',ylabel='Minimum worst monthly error (%)',ylim=(0,9))
b.legend(frameon=False,loc='upper left')
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
fig.savefig('residuals.png',dpi=160)
