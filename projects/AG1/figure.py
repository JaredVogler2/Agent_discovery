"""AG1 nominal panel and joint ranking uncertainty, fractions of band power."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

power=pd.read_csv('power.csv').query('scenario=="base"')
power['month']=pd.to_datetime(power.time,unit='s',utc=True).dt.strftime('%b')
j=pd.read_csv('joint.csv').query('marginal_low<=0 and marginal_high>=0')
fig,axs=plt.subplots(1,3,figsize=(12.8,4.6),layout='constrained',
                     gridspec_kw={'width_ratios':[1,1,1.14]})
teal,red,gray='#006864','#bb4216','#b4c2cf'
for ax,N in zip(axs,[180,270]):
    z=power[power.normal==N]
    u=np.arange(12)
    ax.hlines(u,z.scalar_lo,z.scalar_hi,color=gray,lw=7,label='Scalar bounds')
    ax.hlines(u,z.lo,z.hi,color=teal,lw=4,label='Two harmonics')
    ax.scatter(z.mem,u,color=red,s=24,zorder=3,label='Maximum entropy')
    ax.set(xlim=(0,1.0),yticks=u,yticklabels=z.month,ylim=(11.6,-.6),xlabel='Incident fraction')
    ax.set_title(f'Face toward {N}°',loc='left')
ax=axs[2]
y=np.arange(len(j))
ax.axvline(0,color='gray',ls=':',zorder=1)
ax.hlines(y,j.marginal_low,j.marginal_high,color=gray,lw=9,label='Separate laws')
ax.hlines(y,j.lo,j.hi,color=teal,lw=4,label='Same law')
ax.scatter(j.mem,y,color=red,s=30,zorder=3,label='Maximum entropy')
for i,(_,row) in enumerate(j.iterrows()):
    month=power[power.idx==row.idx].month.iloc[0]
    ax.text(-.057,i-.15,f'{month}   {int(row.N)}° − {int(row.J)}°',fontsize=10,color='#233950')
ax.set(ylim=(2.55,-.65),yticks=[],xlabel='Difference in incident fractions')
ax.set_title('All three ambiguous pairs',loc='left')
for ax in axs:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='x',alpha=.15)
axs[2].spines['left'].set_visible(False)
for ax in [axs[0],axs[2]]:
    ax.legend(loc='upper left',bbox_to_anchor=(0,-.14),fontsize=8,frameon=False,ncol=2)
fig.savefig('figure.png',dpi=175)
