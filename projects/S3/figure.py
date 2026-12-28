"""Illustrate the exact balanced counterexample."""
import os
os.environ.setdefault('XDG_CACHE_HOME','/tmp/s3-plot')
os.environ.setdefault('MPLCONFIGDIR','/tmp/s3-plot')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

j=np.array([-8,-7,-6,-3,0,4,5,7,8])
fig,(top,ax)=plt.subplots(2,1,figsize=(8,4.8),height_ratios=[1,5],sharex=True)
fig.subplots_adjust(left=.11,right=.97,top=.89,bottom=.14,hspace=.15)
top.set_title('Nine equal weights centered on zero',loc='left',fontsize=13)
top.scatter(np.arange(-8,9),np.zeros(17),marker='s',s=130,color='#dfe4ea')
top.scatter(j,np.zeros(9),marker='s',s=130,color='#182f48')
top.set_axis_off()
x=np.linspace(-8,8,1601)
ax.axvline(0,ls=':',color='#586a7e')
for z,k,c in [(.5,-7,'#ad4620'),(.9,6,'#006e77')]:
    y=(z**((x[:,None]-j)**2)).mean(axis=1)
    peak=np.mean(z**((k-j)**2))
    ax.plot(x,y,lw=2,color=c,label=f'z = {z}   |   integer peak {k:+}')
    ax.scatter(k,peak,s=65,color=c,zorder=4,edgecolors='white')
ax.set(xlim=(-8.6,8.6),ylim=(0,.515),xticks=range(-8,9),ylabel='Mean kernel score',xlabel='Lag in pixel transit times   (negative means the blend leads)')
ax.legend(loc='upper left',frameon=False)
ax.spines[['top','right']].set_visible(False)
fig.savefig('front.png',dpi=160)
