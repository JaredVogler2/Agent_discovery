"""Within-year comparisons in annual percentage points."""
import matplotlib.pyplot as plt
import numpy as np
from validate import read

def panel(file,system):
    return [r for r in read(file) if r[system]=='home' and r['lag']=='0' and r['m']=='9'
            and int(r['y'])<=2022 and ('step' not in r or float(r['step'])==.5)]
initial=panel('losses','category')
stress=panel('rounding','cat')
assert [r['y'] for r in initial]==[r['y'] for r in stress]
years=[int(r['y']) for r in initial]
x=np.arange(len(years))
gain=np.array([float(r['oracle'])/3-float(r['later_mae']) for r in initial])
carry=np.array([float(r['gain']) for r in stress])
fig,(a,b)=plt.subplots(1,2,figsize=(11,3.7),layout='constrained',sharey=True)
for ax,data,label in [(a,gain,'Midpoint gain over frozen-path oracle'),(b,carry,'Rounded carry gain over midpoint')]:
    ax.axvspan(10.5,13.6,color='#eeeeee')
    ax.axhline(0,lw=.7,color='#404040')
    ax.bar(x,data,color=np.where(data>0,'#02685d','#a34513'),width=.72)
    ax.set_xticks(x,years,rotation=55,fontsize=8)
    ax.set(title=label,xlim=(-.7,13.7))
    ax.spines[['top','right']].set_visible(False)
a.set_ylabel('Reduction in annual absolute error (pp)')
fig.savefig('paired.png',dpi=160)
