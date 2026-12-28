"""Plot the Gaussian rate check and empirical ambiguity radii."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def load(name):
    with open(name) as src:
        return list(csv.DictReader(src))


scores, drift = load("scores.csv"), load("drift.csv")
fig, (a,b) = plt.subplots(1,2,figsize=(10,4.4), layout="constrained")
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',alpha=.23)
for i,mask in enumerate(('011442793','008462852')):
    for k,(f,col,key,label) in enumerate([('0.2','#41464d','m_known','Known pointing'),
                                          ('0.2','#006f86','m_L','Free, f = 0.2'),
                                          ('0.5','#b63816','m_L','Free, f = 0.5')]):
        rows=[r for r in scores if (r['set'],r['model'],r['f'])==(mask,'gauss',f)]
        ds=sorted({float(r['d']) for r in rows})
        a.loglog(ds,[np.median([float(r[key]) for r in rows if float(r['d'])==d]) for d in ds],
                 color=col,ls=['-',':'][i],marker=['o','s'][i],ms=4,label=label if i==0 else None)
        if not k:
            continue
        rows=[r for r in drift if (r['set'],r['model'],r['f'])==(mask,'prf',f)]
        b.plot([int(r['theta']) for r in rows],[100*float(r['eps']) for r in rows],
               color=col,ls=['-',':'][i],label=f"{'AB'[i]}, f = {f}")
a.legend(frameon=False,fontsize=9)
a.set(xlabel="Separation (pixels)",ylabel="Median host residual L",title="A    Gaussian response")
b.set(xticks=[0,90,180,270,360],xlabel="Sky direction (degrees)",ylabel="Minimum amplitude tolerance (%)",
      title="B    Empirical response at 0.25 pixel",ylim=(0,1.28))
b.axhline(1,ls='--',color='#41464d',lw=.8)
b.legend(ncol=2,frameon=False,fontsize=9,loc='upper center')
fig.savefig('figure.png',dpi=180)
