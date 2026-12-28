import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
blue='#126170'
red='#A83E26'
fig,ax=plt.subplots(1,3,figsize=(12.4,3.8),layout='constrained',gridspec_kw={'width_ratios':[1,1.3,1.15]})
for a,t in zip(ax,['A   Interior reversal','B   Simulated orders','C   Pooled tolerance']):
    a.set_title(t,loc='left',weight='bold',pad=15)
t=np.linspace(1,2,501)
r=(t+1.5)**2/(.751*(t+.5)*(t+4.5))
ax[0].plot(t,r,color=blue,lw=2.4)
ax[0].scatter(t[::250],r[::250],color=[blue,red,blue],zorder=3)
ax[0].axhline(1,ls='--',color='#777777')
ax[0].set(xlabel='Small-drop correction',ylabel='EI30 ratio A / B',ylim=(.996,1.011),yticks=[.996,1,1.004,1.008])
ax[0].ticklabel_format(useOffset=False)
s=pd.read_csv('stable.csv')
labels=['Independent','Independent + gauge','Shared','Shared + gauge']
counts=[((s[k+'l']>1+1e-8)|(s[k+'h']<1-1e-8)).sum() for k in ('i0','i5','s0','s5')]
ax[1].barh(range(4),counts,color=['#90bfc5',blue]*2,height=.62)
for i,(n,label) in enumerate(zip(counts,labels)):
    ax[1].text(n+20,i,str(n),va='center')
    ax[1].text(0,i-.4,label,va='bottom')
ax[1].set(xlim=(0,1060),yticks=[],ylim=(3.55,-.9),xlabel='Strict orders out of 1,000')
ax[1].spines['left'].set_visible(False)
p=pd.read_csv('pool.csv').query('lower<1 and filter==0.5')
for i,(col,label) in enumerate([('pair','Worst pair'),('pool','All days')]):
    vals=p[col].values*100
    ax[2].scatter(range(1,21),vals[1:],s=20,color=[blue,red][i],label=label)
    ax[2].axhline(vals[0],color=[blue,red][i],ls='--',lw=1)
ax[2].set(xlim=(0,21),ylim=(16,22),xticks=[1,5,10,15,20],ylabel='Minimum tolerance (%)',xlabel='Omitted day in date order')
ax[2].legend(ncols=2,frameon=False,fontsize=8,loc='upper center')
fig.savefig('diagnostic.png',dpi=180)
