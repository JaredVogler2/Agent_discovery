"""Sharp onset bound and explicit C2 limbs."""
from core import bound
import csv
from fractions import Fraction
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ink,teal,rust='#18334b','#087970','#ae4c28'
plt.rcParams.update({'font.size':10,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink})
fig,(l,r)=plt.subplots(1,2,figsize=(11.1,4.1),layout='constrained')
for ax in [l,r]:
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    ax.grid(color='#e1e8ee',lw=.7)
    ax.set_axisbelow(True)
gaps=np.linspace(0,.65,500)
for n,name,col in [(2,'Two wedges',ink),(3,'Wedge and quadratic width',teal)]:
    eta=[bound(n,d) for d in gaps]
    l.plot(eta,gaps,label=name,c=col,lw=2.2)
    v=next(float(row['max_gap']) for row in csv.DictReader(open('gaps.csv')) if row['n']==str(n) and row['eta']=='1/2')
    l.scatter([.5],[v],s=28,color=col)
    l.text(.53,v+.016,f'{v:.3f}',color=col)
l.set(xlabel='Minimum edge intensity / plateau',ylabel='Largest hidden delay / H',xlim=(.2,1),ylim=(0,.62))
l.legend(frameon=False)
l.set_title('A    Sharp onset',loc='left',pad=14,weight='bold')
rows=list(csv.DictReader(open('density.csv')))
for sign,col,lab in [('0',rust,'Later inflection'),('1',teal,'Earlier inflection')]:
    xs=[];zs=[]
    for row in rows:
        if row['epsilon']!='1/100' or row['sign']!=sign: continue
        lo,hi=[float(Fraction(row[p])) for p in ('left','right')]
        x=np.linspace(lo,hi,2001)
        y=np.polyval([float(Fraction(t)) for t in row['descending_coefficients'].split()],x)
        xs.extend(x); zs.extend(y)
    j=int(np.argmax(zs))
    r.plot(xs,zs,c=col,label=lab,lw=1.9)
    r.scatter(xs[j],zs[j],c=col,s=25)
r.set(xlabel='Position / H',ylabel='Normalized intensity slope',ylim=(0,1.55),xlim=(0,1))
r.legend(frameon=False,loc='lower center')
r.set_title('B    Smooth limbs with distinct inflections',loc='left',pad=14,weight='bold',fontsize=11)
fig.savefig('figure.png',dpi=160)
