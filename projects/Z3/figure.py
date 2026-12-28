"""Record diagnostics and manuscript figure."""
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
d=pd.read_csv('within.csv.gz')
daily=pd.read_csv('daily.csv.gz')
for table in (d,daily):
    for mode,g in table.groupby('mode'):
        print(mode,'mean width',round((g.sup-g['inf']).mean(),6))
f=d[d['mode']=='main'].merge(pd.read_csv('sample.csv'))
bad=f.c1.isnull()
ratio=10**((f.p10-f['eq']-1)/1000)
floor=10**((2000-f['eq']-.5)/1000)
floor95=10**((f.p95-f['eq']-1)/1000)
assert (bad==(30*ratio+255*floor95+15*floor>300)).all()
print('incompatible based on top 30 alone',sum(30*ratio>300),'on all lower limits',sum(bad))
mask=f.c1>.5000001
top=mask&(ratio>6.000001)
print('high L10',sum(top),'low L10')
print(f.loc[mask&~top,['site','stamp','eq','p10','p95','c1']].to_string(index=False))
print('joint',(d.c1>.5000001).groupby([d.site,d.stamp]).all().sum())
site=f.assign(top=top,other=mask&~top).groupby('site')[['top','other']].sum().sort_values('top')
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.8),layout='constrained')
blue='#14656a'
red='#bc4d26'
a.barh(site.index,site.top,color=blue,label='High L10')
a.barh(site.index,site.other,left=site.top,color=red,label='Low L10')
a.set_title('A   Five-minute certificates',loc='left')
a.set_xlabel('Records forcing a capped majority')
a.legend(frameon=False,loc='lower right')
main=daily.query("mode=='main'").merge(pd.read_csv('days.csv'))
b.scatter(main.capped,main.c1,s=8,color=blue,alpha=.25,linewidth=0)
b.plot([0,1],[0,1],color='k',linewidth=.8)
b.axhline(.5,ls='--',color=red,lw=1)
b.axvline(.5,ls='--',color=red,lw=1)
b.set(xlabel='Observed capped share',ylabel='Lower bound from rounded summaries',xlim=(-.03,1),ylim=(-.03,1))
b.set_title('B   Interior windows',loc='left')
for ax in (a,b):ax.spines[['top','right']].set_visible(False)
fig.savefig('figure.png',dpi=155)
