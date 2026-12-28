import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

blue,red,gray,teal='#1b597c','#ad4232','#656868','#117565'
fig,axs=plt.subplots(1,3,figsize=(12.3,4.1))
ax=axs[0]
raw=np.loadtxt('Nelson.csv',delimiter=',',skiprows=1)[:,3:]
for k,name,color in [(0,'Biscuit',red),(1,'Type I',blue),(2,'Type II red',teal)]:
    z=raw[[9,8,7],k]/raw[[9,8,7]].sum(axis=1)
    ax.plot(np.arange(3),z/max(z),marker='o',lw=2,color=color,label=name)
ax.set(title='A   Each level has a low point',ylabel='Share / maximum in this triple',xticks=range(3),xticklabels=['10','9','8'],xlabel='Depth level',ylim=(-.04,1.1),xlim=(-.16,2.16))
ax.legend(frameon=False,fontsize=9,loc='center left',bbox_to_anchor=(.04,.33))
ax=axs[1]
rows={(r['coding'],r['flags']):r for r in csv.DictReader(open('scenarios.csv'))}
for j,(flag,label,color) in enumerate([('111','Keep all three',blue),('101','Withhold depth 10 only',red)]):
    y=[int(rows[k,flag]['BC'])+int(rows[k,flag]['CB']) for k in ('six','pooled','five','three')]
    ax.bar(np.arange(4)+.19*(2*j-1),y,.37,color=color,label=label)
    for i,n in enumerate(y):
        ax.text(i+.19*(2*j-1),n+3,str(n),ha='center',fontsize=8)
ax.set(title='B   Quartets giving a direction',xticks=range(4),xticklabels=['6','4','5','3'],xlabel='Number of types',ylabel='Quartets out of 210',ylim=(0,220))
ax.legend(loc='upper left',frameon=False,fontsize=9)
ax=axs[2]
rows=list(csv.DictReader(open('quartets.csv')))
for mode,label,sign,color in [('six','Six, B before C','BC',blue),('pooled','Pooled, B before C','BC',teal),('pooled','Pooled, C before B','CB',red)]:
    s=sorted(int(x['forced']) for x in rows if x['mode']==mode and x['original']==sign)
    ax.step([0]+s,[0]+list(np.arange(1,len(s)+1)/len(s)),where='post',color=color,lw=2,label=label)
ax.set(title='C   Cost of forced reversal',xlabel='Fragments recoded',ylabel='Fraction at or below',ylim=(-.02,1.05))
ax.legend(loc='lower right',frameon=False,fontsize=9)
for ax in axs:
    ax.spines[['top','right']].set_visible(False)
fig.tight_layout()
fig.savefig('summary.png',dpi=145)
