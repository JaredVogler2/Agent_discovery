"""Switch counts and signed endpoint ranges from the registered experiment."""
import csv
import matplotlib.pyplot as plt
from orbit import certified

with open('switches.csv') as f:
    rows=[r for r in csv.DictReader(f) if r['mode']=='both']
fig,(a,b)=plt.subplots(1,2,figsize=(10.7,3.7),layout='constrained')
colors=['#076f81','#c94a22']
for col,level,label in zip(colors,['0','100'],['Zero drift','Narrow band']):
    ds=range(21,160)
    counts=[sum(int(r['count']) for r in rows if r['B_nano']==level and int(r['d'])==d) for d in ds]
    a.plot(ds,counts,label=label,color=col,linewidth=1.4)
a.set(title='Robust changes in either direction',xlabel='Rounded inclination (degrees)',ylabel='Lattice cases',xlim=(20,160),ylim=(0,14))
a.legend(frameon=False,loc='upper left',ncols=2)
r=max((r for r in rows if r['direction']=='lose' and r['B_nano']=='100'),key=lambda r:float(r['margin']))
k=int(r['best_k'])
d=int(r['d'])*10**6
b.axvspan(7.4,10,color='#e6f0eb')
b.axvline(10,color='#495864',ls='--',lw=1)
for y,(col,angle,nano,label) in enumerate([(colors[0],d+49*int(r['sign']),4,'Initial'),(colors[1],d,0,'Rounded')]):
    for v,base in [(100,3),(2000,1)]:
        xs=[float(certified(k,angle,nano,w,True)[0])*1e6 for w in [v,0]]
        b.plot(xs,[base-y]*2,'o-',color=col,lw=3,ms=6)
b.set(yticks=range(4),yticklabels=['Wide · rounded','Wide · initial','Narrow · rounded','Narrow · initial'],
      title='One loss of repeat status at 99°',xlabel='Closure error (millionths of a turn)',xlim=(7.4,10.6),ylim=(-.6,3.6))
b.text(9.95,3.34,'Pass',ha='right',fontsize=9)
b.text(10.05,3.34,'Fail',ha='left',fontsize=9)
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
fig.savefig('closure.png',dpi=160)
