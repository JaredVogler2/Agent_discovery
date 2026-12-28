import csv
from statistics import median
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

blue,orange,gray,red='#125b83','#ba6125','#50636d','#9e2240'
fig,ax=plt.subplots(1,3,figsize=(12,3.9),gridspec_kw={'width_ratios':[1.05,1.2,1.05]})
a=ax[0]
for p in (1,2**.5,3**.5):
    a.plot([-1,1],[p,p],color=blue,lw=3)
a.plot([-1,1],[0,0],color=orange,lw=3)
a.plot(0,0,'o',color='black')
a.text(-1,2.07,'Shifted write pulses',color=blue)
a.text(0,-.18,'Fixed read mark',ha='center',va='top')
a.text(-1,.19,'Central reference',color=orange)
for i in (1,2):
    a.add_patch(FancyArrowPatch((1,1),(1,0),connectionstyle=f'arc3,rad={-i}',arrowstyle='-|>',
                                linestyle='--',mutation_scale=12,color=gray))
a.text(1.57,1.32,'Dark\nturns',ha='center',color=gray)
a.set(xlim=(-1.14,2.23),ylim=(-.5,2.48),title='A    One pitch per trial')
a.axis('off')
a=ax[1]
rows=list(csv.DictReader(open('intervals.csv')))
for method,color,label in [('separate',gray,'Separate'),('joint',blue,'Joint bound')]:
    series=[median(float(r['upper'])-float(r['lower']) for r in rows
                   if r['mode']=='normal' and int(r['bits'])==k and r['method']==method) for k in (12,16,20,0)]
    a.plot(range(4),series,'o-',color=color,label=label)
rounded=list(csv.DictReader(open('balanced.csv')))
a.plot(range(3),[median(float(r['max_outer'])-float(r['min_outer']) for r in rounded if int(r['bits'])==k)
                 for k in (12,16,20)],'x--',color=orange,label='Box search')
a.set(xticks=range(4),xticklabels=['12','16','20','Ideal'],ylabel='Median width (mm²/s)',xlabel='Comparisons per pitch',title='B    Diffusivity range',ylim=(1.45,3.16))
a.legend(loc='lower left',frameon=False,fontsize=9)
a=ax[2]
for j,(label,good,bad) in enumerate([('Separate',108,0),('Joint',0,105),('Joint ±60 µs',108,0)]):
    a.barh(j,good,color=blue,label='Contains truth' if j==0 else None)
    a.barh(j,bad,left=good,color=red,label='Excludes truth' if j==0 else None)
    a.barh(j,108-good-bad,left=good+bad,color=gray,label='Empty' if j==0 else None)
a.set(yticks=range(3),yticklabels=['Separate','Joint','Joint ±60 µs'],xlabel='Cases of 108',title='C    Last lag +120 µs',ylim=(-.6,4.45))
a.invert_yaxis()
a.legend(loc='lower left',frameon=False,fontsize=9)
for a in ax[1:]:
    a.spines[['top','right']].set_visible(False)
fig.tight_layout()
fig.savefig('overview.png',dpi=145)
