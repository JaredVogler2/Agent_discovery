"""Contrasts on the ideal grid and selected downstream layouts."""
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from design import budget

def table(path): return list(csv.DictReader(open(path+'.csv')))
bins=table('bins')
weights=[int(x['numerator'])/10000 for x in table('weights')]
penalty=2*budget()@weights
jump=np.array([float(x['cents']) for x in table('ideal') if x['profile']=='jump' and float(x['offset'])==0]).reshape(-1,8)
rows=[x for x in table('branch') if x['profile']=='jump']
navy,teal,rust,blue='#18334b','#137971','#ac4925','#4778a1'
plt.rcParams.update({'font.size':10,'text.color':navy,'axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy})
fig,(l,r)=plt.subplots(1,2,figsize=(11.5,4.2),layout='constrained',sharey=True)
for ax in (l,r):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    ax.grid(axis='y',color='#e3eaee',linewidth=.8)
    ax.set_axisbelow(True)
    ax.axhline(0,color=navy,lw=.9)
    ax.set(xticks=[80,158,250,350,450],xlim=(80,450),xlabel='Location of the 10 K drop (mm)')
l.plot(np.arange(80,451),jump@weights-penalty,color=teal,lw=2,label='Nominal jumps')
l.stairs([float(x['margin']) for x in bins],np.arange(80,451),color=navy,baseline=None,lw=1.35,label='Lower bound by location')
l.axhline(min(float(x['margin']) for x in bins),color=rust,ls='--',label='All monotone profiles')
l.set_title('A    Ideal openings',loc='left',weight='bold',pad=10)
l.set_ylabel('Weighted separation after allowances (cents)')
for end,rad,col in [(660,6,teal),(620,5,rust),(700,4,blue)]:
    y=[x for x in rows if int(x['end'])==end and int(x['radius'])==rad]
    r.plot([int(x['id']) for x in y],[float(x['margin']) for x in y],color=col,label=f'{end} mm bore, {rad} mm vent radius',lw=1.65)
r.set_title('B    With downstream loading',loc='left',weight='bold',pad=10)
for ax in (l,r):
    ax.set(ylim=(-3,13))
    ax.legend(frameon=False,loc='upper left',ncol=1,fontsize=9)
fig.savefig('figure.png',dpi=150)
