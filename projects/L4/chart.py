"""Two panels. All denominators are the nominal cap-only possible turns."""
from matplotlib import pyplot as plt
from matplotlib.ticker import PercentFormatter
import csv

def possible(filename):
    with open(filename) as f:
        return [r for r in csv.DictReader(f) if r['base']=='Y']

d=possible('2024/release.csv')
def pct(data,key):
    return 100*sum(r[key]=='N' for r in data)/len(data)
fig,(a,b)=plt.subplots(1,2,figsize=(10.2,5.4),gridspec_kw={'width_ratios':[1.12,1]})
fig.subplots_adjust(left=.19,right=.96,top=.755,bottom=.18,wspace=.4)
blue='#145684'
red='#b74824'
ink='#1b3745'
fig.text(.025,.923,'Which summaries can rule out a turn beyond 45°?',fontsize=17,fontweight='bold',color=ink)
fig.text(.025,.86,f'2024  •  12 US airports  •  {len(d)} days with a turn possible after suppressing winds up to 3 m/s',fontsize=11)
for ax in [a,b]:
    ax.spines[['left','right','top','bottom']].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='x',color='#dfe6e9')
    ax.xaxis.set_major_formatter(PercentFormatter(100,0))
    ax.tick_params(length=0,pad=6,labelsize=9)
keys=['full','signed','low','axial','octant','radius','eight']
labels=['All-report mode','Transverse component','Slow-only mode','Axial component','Slow vector octant','Slow vector magnitude','8-sector counts']
colors=[ink]*4+[red,blue,'#82989e']
for i,key in enumerate(keys):
    y=pct(d,key)
    a.barh(i,y,color=colors[i],height=.57)
    a.text(y+1.25,i,f'{y:.1f}%',va='center',fontsize=9)
a.set_yticks(range(7),labels)
a.set_xlim(0,80)
a.invert_yaxis()
a.axhline(5.5,color='#b9c5cc',lw=.8,ls='--')
a.set_title('Three-bit summaries and full counts',fontsize=11,fontweight='bold',loc='left',pad=10)
sites=sorted(set(r['site'] for r in d))
for i,s in enumerate(sites):
    days=[r for r in d if r['site']==s]
    y=[pct(days,k) for k in ('octant','radius')]
    b.plot(y,[i,i],color='#b9c5cc',lw=2)
    b.scatter(y,[i,i],color=[red,blue],s=40,zorder=2)
b.set_yticks(range(len(sites)),sites)
b.set_xlim(0,100)
b.invert_yaxis()
b.set_title('Octant and magnitude by airport',fontsize=11,fontweight='bold',loc='left',pad=10)
fig.text(.025,.037,'Share of possible turns excluded. The count histogram uses more information. Derived from filtered NOAA ISD reports.',fontsize=9)
fig.savefig('certification.png',dpi=180)
