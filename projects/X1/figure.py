"""Illustrate the alternating construction and the mixed numerical brackets."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

blue,red,dark='#066e81','#c45629','#233743'
fig,(a,b)=plt.subplots(1,2,figsize=(10,4.7),layout='constrained')
points=np.array([[0,0],[0,1],[1,1],[1,0]])
a.fill(*points.T,facecolor='#eff5f6',edgecolor=dark,lw=2)
for i,(x,y) in enumerate(points):
    base=90-i*90
    S=i%2==0
    for c,ls,angle in [(red,'-',31 if S else 39),(blue,'--',35)]:
        for offset in [0,90]:
            t=np.radians(base+angle+offset)
            a.plot([x,x+.56*np.cos(t)],[y,y+.56*np.sin(t)],color=c,ls=ls,lw=2)
    a.text(x*.58+.21,y*.58+.21,'S  31°' if S else 'C  39°',
           ha='center',va='center',weight='bold',color=dark)
a.text(.5,.5,'β → 35°',ha='center',va='center',fontsize=12,color=blue)
a.set(xlim=(-.56,1.56),ylim=(-.78,1.55),aspect='equal',title='A    Shared cost 4°, independent cost 2°')
a.axis('off')
a.legend(handles=[Line2D([],[],color=red,lw=2,label='Initial'),
                  Line2D([],[],color=blue,ls='--',lw=2,label='Repaired')],
         loc='lower center',ncol=2,frameon=False)
with open('certificates.csv') as src:
    intervals=np.array(sorted([(int(r['ratio_lower']),int(r['ratio_upper'])) for r in csv.DictReader(src)]))/1e9
lo,hi=intervals.T
x=np.arange(1,len(lo)+1)
b.vlines(x,lo,hi,color=red,lw=1.8,zorder=4,label='Enclosing interval')
b.plot(x,(lo+hi)/2,color=blue,lw=1.8,label='Midpoint')
b.axhline(1.5,ls=':',color=dark)
b.axhline(2,ls='--',color=dark,lw=1.2)
b.text(15,2.015,'Sharp upper limit',color=dark)
b.set(xlim=(0,428),ylim=(1.2,2.08),xlabel='Mixed panels ordered by lower endpoint',
      ylabel='Shared / independent correction',title='B    Bounds for 427 panels')
b.legend(loc='lower right',frameon=False)
b.spines[['top','right']].set_visible(False)
fig.savefig('figure.png',dpi=180)
