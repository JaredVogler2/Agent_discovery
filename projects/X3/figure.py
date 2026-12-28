from stress import H,schedule,wave
import matplotlib.pyplot as plt
import numpy as np
x=np.linspace(1,4,601)
fig,(a,b)=plt.subplots(1,2,figsize=(10.4,3.7),layout='constrained')
a.plot(x,[H(t) for t in x],color='#36465a',label='Tie boundary',lw=2)
for kind,label,color in [('affine','Affine','#b24714'),('lipschitz','Lipschitz','#007468')]:
    margin,middle,line=schedule(kind,1)
    a.plot(x,[line(t) for t in x],color=color,label=label,lw=1.8)
    for t in (1,middle,4):
        a.plot([t,t],[line(t),H(t)],color=color,lw=2,linestyle=':')
        a.scatter([t],[line(t)],color=color,s=23,zorder=4)
a.set(xlabel='Duration D',ylabel='Hold',title='Two reversals at total variation one')
a.legend(frameon=False,loc='lower left')
y=np.array([(wave(t,3)-H(t))*1e6 for t in x])
b.axhline(0,lw=.8,color='#36465a')
b.plot(x,y,color='#36465a')
b.fill_between(x,y,where=y>=0,color='#b24714',alpha=.28)
b.fill_between(x,y,where=y<=0,color='#007468',alpha=.28)
b.set(xlabel='Duration D',ylabel='Hold minus boundary (millionths)',title='A smooth hold with six reversals')
for ax in (a,b):ax.spines[['top','right']].set_visible(False)
fig.savefig('boundary.png',dpi=160)
