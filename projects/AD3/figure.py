"""Illustrate the one nominal gain and the role of timing intervals."""
import csv
from fractions import Fraction
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
with open('pairs.csv') as f:
    [p]=[r for r in csv.DictReader(f) if r['mode']=='main' and Fraction(r['p1'])<=Fraction(1,20)<Fraction(r['p_count'])]
A,B=p['A'],p['B']
with open('windows.csv') as f:
    w=[(float(r['lo']),float(r['hi']),int(r['column']),int(r[A]),int(r[B])) for r in csv.DictReader(f)
       if r['block']=='test' and (int(r[A]) or int(r[B]))]
end=max(u for l,u,i,a,b in w if a)
cut=sorted([l for l,u,i,a,b in w if a!=b],reverse=True)[int(p['T'])-1]
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,4),layout='constrained')
shown=sorted([r for r in w if r[1]>=end])
for j,(l,u,i,a,b) in enumerate(shown):
    color='#1d716e' if l>end else '#b95319' if u>=cut else '#758397'
    ax.plot([l,u],[j]*2,color=color,lw=5,solid_capstyle='butt')
ax.axvline(end,color='#758397',ls='--',lw=1)
ax.axvline(cut,color='#b95319',ls=':',lw=1.5)
ax.set(yticks=range(len(shown)),yticklabels=[f'{i}  '+('Both' if a else 'B only') for l,u,i,a,b in shown],
       xlabel='Composite height (m)',ylabel='Field column')
ax.set_title('A   Highest occupied windows',loc='left')
labels=['Count alone','Interval test','Twofold odds range']
values=[float(Fraction(p[k])) for k in ['p_count','p1','p2']]
bx.barh([2,1,0],values,color=['#758397','#1d716e','#b95319'],height=.53)
bx.axvline(.05,color='#3e4143',ls='--')
for y,v in zip([2,1,0],values):bx.text(v+.002,y,f'{v:.3f}',va='center')
bx.set(yticks=[2,1,0],yticklabels=labels,xlabel='Unadjusted tail probability',xlim=(0,.14))
bx.set_title('B   One nominal change',loc='left')
for x in [ax,bx]:x.spines[['top','right']].set_visible(False)
fig.savefig('figure.png',dpi=160)
