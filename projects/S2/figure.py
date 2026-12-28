"""Plot derived speed margins, no raw EFN catalog needed."""
import csv
from matplotlib import pyplot as plt
from matplotlib.ticker import FormatStrFormatter
def read(path):
    with open(path) as f:
        return list(csv.DictReader(f))
jpl=sorted((r for r in read('cneos.csv') if r['date']>='2015' and r['naive']=='1'),key=lambda r:r['date'])
efn=[r for r in read('witness.csv') if r['model']=='primary']
fig,(a,b)=plt.subplots(2,1,figsize=(8.6,6.6))
fig.subplots_adjust(left=.24,right=.955,bottom=.157,top=.792,hspace=.92)
blue='#0d6288'
red='#b54b25'
ink='#132f42'
gray='#677689'
fig.text(.03,.93,'When does a slow-looking fireball cross the escape threshold?',weight='bold',fontsize=14,color=ink)
fig.text(.03,.874,'Signed speed margin relative to local two-body escape speed, in km/s',fontsize=11)
for ax in (a,b):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,pad=7,labelsize=9)
    ax.grid(axis='x',color='#e6e9ed')
    ax.set_axisbelow(True)
    ax.axvline(0,color=ink,lw=1.2)
    ax.set_ylim(2.6,-.6)
a.set_title('CNEOS   |   2015–25 component norms below 11.2 km/s',fontsize=11,pad=12,loc='left',fontweight='bold')
a.set_xlim(-.225,.25)
a.xaxis.set_major_formatter(FormatStrFormatter('%.2f'))
a.set_yticks(range(3),[r['date'][:10] for r in jpl])
for i,r in enumerate(jpl):
    color={'?':gray,'+':blue,'-':red}[r['sign']]
    x,y=float(r['low']),float(r['high'])
    a.plot([x,y],[i,i],'-|',ms=13,lw=4,color=color,markeredgewidth=1.6)
    a.text((x+y)/2,i-.27,{'?':'Height absent','+':'Above','-':'Below'}[r['sign']],ha='center',fontsize=9,color=color)
b.set_title('European Fireball Network   |   Three strict stage reversals',fontsize=11,pad=16,loc='left',fontweight='bold')
b.set_yticks(range(3),[r['code'] for r in efn])
b.set_xlim(-1.6,3.5)
for i,r in enumerate(efn):
    x,y=float(r['initial_margin_floor']),float(r['peak_margin_ceiling'])
    b.plot([x,y],[i,i],color='#bac9d2',lw=2)
    b.scatter(x,i,color=blue,s=45,zorder=3,label='Initial lower bound' if not i else None)
    b.scatter(y,i,color=red,s=45,zorder=3,label='Peak upper bound' if not i else None)
b.legend(frameon=False,loc='upper center',bbox_to_anchor=(.5,-.15),ncol=2,fontsize=9)
fig.text(.03,.025,'Top, display uncertainty with Earth rotation. Bottom, worst cases over all bearings. The two samples are distinct.',fontsize=9)
fig.savefig('margins.png',dpi=180)
