"""Plot reported separation and the two gradient error scales."""
import matplotlib.pyplot as plt
import numpy as np
sp=np.genfromtxt('spans.csv',delimiter=',',names=True)
noise=np.genfromtxt('noise.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
fig,(a,b)=plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
x=sp['N']/80
c,d='#046866','#b14b10'
a.fill_between(x,0,sp['D']*100,color=c,alpha=.09)
a.plot(x,sp['formula']*100,color=d,label='Largest separation',lw=2)
a.plot(x,sp['D']*100,color=c,label='At direct fit noise',lw=2)
a.set(xlabel='Span of acceleration centers (periods)',ylabel='Effective distance separation (cm)',title='Two channels with a double zero',xlim=(1,1.5),ylim=(0,16))
a.legend(frameon=False)
order=['plain','single','double','translated']
rows=[noise[(noise['N']==120)&(noise['mode']==m)][0] for m in order]
x=np.arange(4)
for off,label,col,key in [(-.17,'Noise SD',c,'sd_E'),(.17,'Mistuning peak',d,'max_E')]:
    b.bar(x+off,[r[key] for r in rows],width=.32,color=col,label=label)
b.set(title='Gradient errors at 1.5 periods',xticks=x,xticklabels=['Plain fit','Single\nzero','Double\nzero','Widest\npair'],yscale='log',ylim=(50,1e7),ylabel='Response to 1 nm (Eötvös, log scale)')
b.legend(frameon=False)
for ax in (a,b):
    ax.spines[['top','right']].set_visible(False)
fig.savefig('separation.png',dpi=160)
