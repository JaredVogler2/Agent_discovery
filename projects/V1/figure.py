"""Illustrate the fixed confirmation extreme and the cost of forcing a gap."""
import os,csv
os.environ.setdefault('MPLCONFIGDIR','/tmp/v1-mpl')
os.environ.setdefault('XDG_CACHE_HOME','/tmp/v1-mpl')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

with open('widths1.csv') as f:rows=[r for r in list(csv.reader(f))[1:] if r[0]=='1880']
target,=[np.array(r[3:],dtype=int)[15:46] for r in rows if r[2]=='DG-012']
ref=np.array([r[3:] for r in rows if r[1]!='az619'],dtype=int)
lag=np.arange(-14,15)
def scores(x):
    r=np.sign(np.diff(ref))
    d=np.sign(np.diff(x))
    return np.array([r[:,15+k:15+k+len(d)]@d for k in lag])
clean=scores(target)
gap=scores(np.delete(target,4))
fig,(a,b)=plt.subplots(2,1,figsize=(8,5.8),height_ratios=(1,1))
fig.subplots_adjust(left=.14,right=.965,top=.92,bottom=.10,hspace=.73)
a.axhline(0,color='#999',lw=.7)
for x,color,lab in [(clean,'#266579','31 widths'),(gap,'#ad501c','After one deletion')]:
    means=x.mean(axis=1)
    i=means.argmax()
    a.plot(lag,means,color=color,lw=1.8,label=lab)
    a.scatter(lag[i],means[i],s=45,color=color)
a.set_title('Dog Canyon DG-012 • Modelled start after removing 1899',loc='left')
a.set(xlabel='Start offset from 1895 (years)',ylabel='Mean signed score',xticks=lag[::2])
a.legend(frameon=False,ncols=1,fontsize=9)
margin=np.delete(gap[17]-gap,17,axis=0)
curve=np.sort(margin,axis=1).cumsum(axis=1).min(axis=0)[::-1]
assert curve[56]==2 and curve[57]==-2
b.plot(np.arange(len(curve)),curve,color='#263c52',lw=2)
b.axhline(0,color='#999',lw=1)
b.scatter([56,57],curve[[56,57]],color='#ad501c',s=24)
b.annotate('56 removed, margin +2\n57 removed, margin −2',xy=(57,-2),xytext=(60,curve[15]),
           arrowprops=dict(arrowstyle='->'),fontsize=9)
b.set_title('The false +3 offset survives every deletion of up to 56 reference trees',loc='left')
b.set(xlabel='Reference trees removed from 85',ylabel='Worst total margin',xlim=(-1,86))
for ax in (a,b):ax.spines[['top','right']].set_visible(False)
fig.savefig('radius.png',dpi=155)
