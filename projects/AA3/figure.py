"""AA3, layout and comparisons based on the archived count tables."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import PercentFormatter

ink,teal,rust,light='#18344b','#077971','#b34d26','#cce5e1'
plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
fig,(l,r)=plt.subplots(1,2,figsize=(11.8,4.6),layout='constrained',gridspec_kw={'width_ratios':[1,1.2]})
for ax in [l,r]:
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    ax.set_axisbelow(True)
l.set_title('A    A divide moves four cells',loc='left',pad=14,weight='bold')
for y,cut,label in [(3,10,'Earlier labels'),(2,14,'Later labels')]:
    l.text(0,y+.67,label)
    l.barh(y+.25,cut,.5,color=teal)
    l.barh(y+.25,20-cut,.5,left=cut,color=ink)
    for i in range(1,20): l.plot([i,i],[y,y+.5],c='white',lw=.55)
for y,n in [(1.18,0),(.58,1),(-.02,2)]:
    l.barh(y+.2,20,.39,color=light)
    l.barh(y+.2,4-2*n,.39,left=10+n,color=rust)
    l.text(.35,y+.2,f'Radius {n}',va='center')
    l.text(19.7,y+.2,f'{40-n*20} lost',va='center',ha='right',weight='bold')
for i in (10,14): l.plot([i,i],[1.6,3.54],ls=':',color=rust,lw=1.4)
l.text(0,-.32,'One row shown. Counts cover ten rows.',va='top',fontsize=9)
l.set(xticks=[],yticks=[],ylim=(-.68,4.04),xlim=(-.1,20.1))
r.set_title('B    Unmatched share of common ice',loc='left',pad=14,weight='bold')
labels=['Record, 40 m','SGI ID, 0 m','SGI ID, 40 m','Interior, 40 m','Relaxed floor, 40 m']
for stage,offset,color,period in [('dev',.16,ink,'1973–2010'),('transfer',-.16,teal,'2010–2016')]:
    table={(x['grid'],int(x['radius']),x['column']):x for x in csv.DictReader(open(stage+'-results.csv'))}
    values=[float(table[key]['fraction']) for key in [('record',40,'n'),('base',0,'n'),('base',40,'n'),('base',40,'interior')]]
    row=table['base',40,'n']
    values.append(int(row['relaxed_lost'])/int(row['common']))
    for i,v in enumerate(values):
        y=4-i+offset
        r.barh(y,v,.29,color=color,label=period if i==0 else None)
        r.text(v+.001,y,f'{v:.2%}',va='center',fontsize=9)
r.set(yticks=range(5),yticklabels=labels[::-1],xlim=(0,.069),ylim=(-.58,5.2))
r.xaxis.set_major_formatter(PercentFormatter(1,decimals=0))
r.grid(axis='x',color='#e3e9ed')
r.legend(loc='upper left',frameon=False,ncol=2)
fig.savefig('figure.png',dpi=155)
