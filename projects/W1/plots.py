"""Recreate design schematic and synthetic singleton fractions."""
import csv
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import PercentFormatter
blue='#115f89'
orange='#bc4e23'
ink='#143448'
green='#237b73'
grey='#627588'

fig,axes=plt.subplots(1,2,figsize=(10,4.8),gridspec_kw={'width_ratios':[1.1,1]})
fig.subplots_adjust(top=.76,bottom=.18,wspace=.28,left=.09,right=.965)
a,b=axes
fig.text(.035,.91,'Separating row aliases with a shutter ratio and a frame gap',fontsize=16,color=ink,weight='bold')
fig.text(.035,.835,'A shared row period d  •  frame-start separation (1000.5 ± δ) d  •  two rectangular exposures',fontsize=11)
for ax in axes:
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0,labelsize=9)
for j in range(2):
    for k in range(3):
        x=k
        y=6-4*j-k
        width=[1.,.8][j]
        a.add_patch(Rectangle((x,y-.26),width,.52,fc=[blue,orange][j]))
        a.text(x+width/2,y,['d','0.8 d'][j],ha='center',va='center',fontsize=9,color='white')
for t in range(4):
    a.axvline(t,color='#e3e9ed',zorder=0,lw=.8)
a.set_xticks(range(4))
a.set_yticks([6,5,4,2,1,0],['Row 0','Row 1','Row 2']*2)
a.set_ylim(-.6,7.5)
a.set_xlim(-.08,3.2)
a.text(.02,6.85,'Frame 1',color=blue,weight='bold',fontsize=11)
a.text(.02,2.85,'Frame 2',color=orange,weight='bold',fontsize=11)
a.set_xlabel('Row periods from each frame start',labelpad=8)
b.set_xlim(-.75,4.6)
b.set_ylim(-.55,2.1)
b.set_xticks(range(5),[str(i) for i in range(5)])
b.set_yticks([0,1],['Odd','Even'])
b.set_xlabel('Order modulo five from the harmonic ratio',labelpad=8)
for n in range(-4,5):
    i,j=n%5,1-n%2
    b.scatter(i,j,s=825,color=[orange,blue][j])
    b.text(i,j,f'{n:+d}' if n else '0',va='center',ha='center',color='white',weight='bold')
b.text(-.4,1.8,'Signed order n',color=ink,weight='bold',fontsize=11)
b.text(-.4,1.52,'Frame phase separates remaining pairs',color=grey,fontsize=9)
fig.text(.035,.033,'Exact model. Opposite parities within one column differ by half a frame-phase cycle before timing error.',fontsize=9,color=ink)
fig.savefig('design.png',dpi=180)
plt.close(fig)

def read(file):
    with open(file) as f:
        return list(csv.DictReader(f))
grid=read('summary.csv')
cont=read('continuous_summary.csv')
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.7))
fig.subplots_adjust(left=.08,right=.96,bottom=.21,top=.73,wspace=.22)
fig.text(.035,.91,'How often did only one alias order survive?',weight='bold',fontsize=16,color=ink)
fig.text(.035,.835,'Simulated, bounded quantization error  •  true order retained in every joint list',fontsize=11)
for ax in (a,b):
    ax.set_ylim(-3,104)
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.set_yticks([0,25,50,75,100])
    ax.yaxis.set_major_formatter(PercentFormatter(100,0))
    ax.tick_params(length=0,labelsize=9,pad=6)
    ax.grid(axis='y',color='#dbe3e8')
for i,(k,label,color) in enumerate([('phase','Timing',grey),('harmonic','Harmonics',green),
                                   ('unsigned','Unsigned + timing',orange),('joint','Joint',blue)]):
    v=[100*int(r[k])/int(r['total']) for r in grid if r['subset']=='all' and r['condition'].isdigit()]
    a.bar([x+(i-1.5)*.19 for x in range(3)],v,width=.175,color=color,label=label)
a.set_xticks(range(3),['10-bit','12-bit','16-bit'])
a.set_title('Fourier grid, 256 rows',loc='left',weight='bold',fontsize=12,pad=10)
a.legend(frameon=False,fontsize=8,ncol=2,loc='upper center',bbox_to_anchor=(.5,-.12))
for bits,color in [('12',orange),('16',blue)]:
    table={int(r['subset'][5:]):100*int(r['singleton'])/int(r['total']) for r in cont if r['bits']==bits and r['subset'].startswith('order')}
    b.plot(sorted(table),[table[i] for i in sorted(table)],'-o',ms=5,color=color,label=bits+'-bit')
b.set_xticks(range(-4,5))
b.set_title('Continuous frequencies, 512 rows',loc='left',weight='bold',fontsize=12,pad=10)
b.set_xlabel('Signed alias order',fontsize=10)
b.legend(frameon=False,fontsize=9,ncol=2,loc='lower center')
fig.savefig('rates.png',dpi=180)
