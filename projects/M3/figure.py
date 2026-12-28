"""Wavelength-order certificate and consequences of the isolation screen."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def read(name):
    with open(name) as src:
        return list(csv.DictReader(src))

catalog=read('lines.csv')
rows=read('band.csv')
fig,axes=plt.subplots(1,2,figsize=(10.8,4.3),layout='constrained',gridspec_kw={'width_ratios':[1.2,1]})
a,b=axes
colors=['#1a6680','#b74c1d','#633690']
for ix,ids in enumerate([[3,4,12,13,16,17],[1,2,9,10,22,23]]):
    part=[catalog[i-1] for i in ids]
    energies=sorted(set(float(x['energy_K']) for x in part))
    for j,e in enumerate(energies):
        w=sorted(float(x['wavelength_um']) for x in part if float(x['energy_K'])==e)
        a.plot(w,[4-ix*4+j]*2,'o-',color=colors[j],lw=2,ms=6)
    a.text(1.67,6.48-4*ix,['Primary winner    D = 0.021','Wider band    D = 0.291'][ix],weight='bold',size=10)
a.axvline(2.8,ls=':',color='#5b6471',lw=1)
a.set(xlim=(1.65,2.87),ylim=(-.5,7.1),yticks=[0,1,2,4,5,6],yticklabels=['Low','Middle','High']*2,
      xlabel='Wavelength (μm)',title='A    Two lines per upper level')
for i,res in enumerate(['100','1000','2700']):
    for j,iso in enumerate(['0','1']):
        r=next(x for x in rows if (x['case'],x['floor'],x['R'],x['isolation'],x['mode'])==('primary','0.01',res,iso,'one'))
        h=int(r['eligible'])
        b.bar(i+(j-.5)*.34,h,width=.32,color=['#799aa5','#194859'][j],
              label=['Selected lines only','Catalog isolation'][j] if i==0 else None)
        b.text(i+(j-.5)*.34,h+5,str(h),ha='center',size=9)
b.set(title='B    Panels clearing D > 0.10',xticks=range(3),xticklabels=['100','1,000','2,700'],ylim=(0,340),
      xlabel='Resolving power',ylabel='Count up to 4.8 μm')
b.legend(frameon=False,loc='upper left',fontsize=9)
for ax in axes:
    ax.spines[['right','top']].set_visible(False)
fig.savefig('figure.png',dpi=175)
