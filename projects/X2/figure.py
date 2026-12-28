import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def rows(name):
    return list(csv.DictReader(open(name+'.csv')))


fig,axes=plt.subplots(1,3,figsize=(12,4.1),gridspec_kw={'width_ratios':[1.2,1,1.1]})
blue,orange,green,gray='#185781','#bc5421','#137764','#4e565a'
v=axes[0]
data=np.array([[float(row[k]) for k in ('x','y')] for row in rows('inputs')
              if row['case']=='24' and row['index']!='6'])
for i,(x,y) in enumerate(data.reshape(3,2,2)):
    v.plot(*np.array([x+.31*(x-y),y+.2*(y-x)]).T,color=gray,ls='--',lw=1)
    v.scatter(*x,color=blue,label='First date' if i==0 else None)
    v.scatter(*y,color=orange,marker='s',label='28 sidereal days later' if i==0 else None)
v.set(title='A   Paired sidereal times',xlabel='First dial coordinate (mm)',ylabel='Second coordinate (mm)',ylim=(-40,83))
v.legend(frameon=False,fontsize=9,loc='lower right')
v=axes[1]
for i,(name,color,label) in enumerate([('free',gray,'Free'),('plumb',green,'Plumb'),('anchor',blue,'Anchor')]):
    vals=sorted(float(row[name]) for row in rows('response.csv'.split('.')[0]) if row['model']=='ellipse')
    v.plot(vals,np.arange(1,len(vals)+1)/len(vals),color=color,label=label,lw=2)
v.set(xscale='log',xlabel='Local response (mm/s)',ylabel='Fraction at or below',title='B   Clock sensitivity')
v.legend(loc='center left',bbox_to_anchor=(.34,.47),frameon=False,fontsize=9)
v=axes[2]
for model,color,label in [('circle',blue,'Circular'),('ellipse',orange,'Kepler')]:
    vals=sorted(float(r['radius_mm']) for r in rows('finite') if r['delta']=='1800' and r['valid']=='1' and int(r['case'])//162==int(model=='ellipse'))
    v.plot(np.arange(1,len(vals)+1),np.array(vals)*1000,color=color,label=label,lw=2)
v.axhline(5,ls='--',color=gray,lw=1.2)
v.set(title='C   Thirty-minute alternatives',ylabel='Midpoint error (µm)',xlabel='Rank within orbit')
v.legend(loc='upper left',fontsize=9,frameon=False)
for v in axes:
    v.spines[['top','right']].set_visible(False)
fig.tight_layout()
fig.savefig('summary.png',dpi=150)
