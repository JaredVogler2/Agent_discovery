"""Original plan-view diagrams and sensitivity plot."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
from contact import widths,lock
from validate import pair,class_mask,forces

blue,orange,red,gray='#176880','#ce812c','#a3283d','#465061'
k,l,cells=pair()
masks=[class_mask(M,k,l)[0] for M in cells]
fig,axes=plt.subplots(1,3,figsize=(12,4.5),gridspec_kw={'width_ratios':[1,1,1.14]})
for idx,(ax,M) in enumerate(zip(axes,cells)):
    W,V=widths(k)*.25,widths(l)*.25
    def rect(x,y,w,h,col):
        ax.add_patch(Rectangle((x,y),w,h,facecolor=col,edgecolor='none'))
    for j,v in enumerate(V):
        rect(j-v/2,-.5,v,6,orange)
    for i,w in enumerate(W):
        rect(-.5,i-w/2,6,w,blue)
    for i,j in np.ndindex(M.shape):
        if not M[i,j]:
            rect(j-V[j]/2,i-W[i]/2-.04,V[j],W[i]+.08,orange)
    for j in range(6):
        if M[0,j]!=M[1,j]:
            ax.plot(j,.5,'o',markersize=6,color=red,markeredgecolor='white')
    gamma=lock(k,l,masks[idx])[0]
    ax.set(title=f'Cell {"AB"[idx]}    {gamma:.2f}°',xlim=(-.56,5.56),ylim=(5.56,-.56),
           xticks=range(6),yticks=range(6),aspect='equal',xlabel='Weft column',ylabel='Warp row')
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
ax=axes[2]
rs=np.linspace(1.9,2.1,101)
for m,color,label in zip(masks,[blue,orange],['A','B']):
    ax.plot(rs,[lock(k,l,m,r=r)[0] for r in rs],color=color,label=label,lw=2.3)
ax.axvline(2,ls='--',lw=1,color=gray)
ax.set(xlabel='Width ratio',ylabel='Geometric limit (degrees)',title='Fixed weave patterns',xticks=[1.9,2.,2.1],ylim=(29,44))
ax.spines[['top','right']].set_visible(False)
ax.legend(frameon=False,loc='center left')
fig.tight_layout()
fig.savefig('design.png',dpi=160)
