"""Report-level comparisons, no population weighting."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

with open('bounds.csv') as f:
    rows=[{k:(int(v) if k!='binding' else v) for k,v in r.items()} for r in csv.DictReader(f)]
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.3),layout='constrained')
for ax in a,b:
    ax.spines[['top','right']].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dce2e8')
colors=['#64748b','#13736b','#ba4921']
a.plot([0,100],[0,100],ls='--',color='#a5adba',lw=1)
for color,key in zip(colors,('tie','MED','loss')):
    sub=[r for r in rows if r['T']==480 and r['binding']==key]
    a.scatter([100*r['pooled_upper']/r['N'] for r in sub],[100*r['split_upper']/r['N'] for r in sub],
              label={'tie':'Tie','MED':'Major day','loss':'Supply loss'}[key]+f' ({len(sub)})',
              color=color,s=14,alpha=.85,linewidths=0)
a.set(title='A   Two outages of at least eight hours each',xlabel='Pooled upper bound (% of accounts)',
      ylabel='Split upper bound (% of accounts)',xlim=(-2,102),ylim=(-2,102))
a.legend(title='Tighter classification',loc='upper left',fontsize=9,frameon=False)
for j,(key,lab) in enumerate([('frequency_max','≥5 pp vs frequency'),('pooled_upper','≥1 pp vs pooled')]):
    counts=[]
    for t in [120,240,480,720]:
        counts.append(sum((r[key]-r['split_upper'])*100>=(5 if j==0 else 1)*r['N'] for r in rows if r['T']==t))
    bars=b.bar([i+.36*(j-.5) for i in range(4)],counts,width=.34,label=lab,color=colors[1+j])
    b.bar_label(bars,padding=3,fontsize=9)
b.set_xticks(range(4),['2','4','8','12'])
b.set(title='B   Reports with a tighter upper bound',xlabel='Minimum hours per interruption',ylabel='Utility-state rows (of 581)',ylim=(0,650))
b.legend(loc='upper left',bbox_to_anchor=(0,.995),fontsize=9,frameon=False,ncol=2,columnspacing=.8)
fig.savefig('outages.png',dpi=180)
