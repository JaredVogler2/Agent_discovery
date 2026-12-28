"""Illustrate common vs targeted interpolation paths in Papunesia."""
import os,csv
os.environ.setdefault('MPLCONFIGDIR','/tmp/q3-mpl')
os.environ.setdefault('XDG_CACHE_HOME','/tmp/q3-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fractions import Fraction as F

with open('margins.csv') as f:
    rows=[r for r in csv.DictReader(f) if r['model']=='family' and r['area']=='Papunesia']
r,=[r for r in rows if r['rival']=='SVO']
with open('raw.csv') as f:
    t=[q for q in csv.DictReader(f) if q['family']=='Trans-New Guinea' and q['area']=='Papunesia']
assert all(u['order']=='SOV' for u in t)
start=int(r['start'])
end=float(F(r['end']))
floor=float(F(r['min_size']))
loss=len(t)-1
fig,ax=plt.subplots(figsize=(8.2,4.9))
fig.subplots_adjust(left=.13,right=.965,top=.87,bottom=.14)
ax.set_title('Papunesia • How the SOV lead changes',loc='left',fontsize=14)
ax.axhline(0,color='#182634',lw=.9)
ax.plot([0,1],[start,end],lw=2.5,color='#0b6d70')
ax.plot([0,1],[start,start-loss],lw=2.5,color='#b64917')
ax.axhline(floor,ls='--',color='#506b7e',lw=1.6)
ax.scatter([start/loss],[0],s=44,color='#b64917')
ax.text(.55,30,'All families together',color='#0b6d70',weight='bold')
ax.text(.39,15,'Minimum under the size-only constraints',color='#435c6d')
ax.text(.50,3,'Tie at 30/67',color='#b64917')
ax.text(.10,-25,'Trans-New Guinea only',color='#b64917',weight='bold')
ax.set(xlabel='Fraction of the change from one vote per record to one per family',
       ylabel='Weighted SOV minus SVO count',xlim=(0,1),ylim=(-41,38))
ax.spines[['top','right']].set_visible(False)
fig.savefig('weights.png',dpi=155)
