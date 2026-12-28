import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np
from certify import load
from search import ref

blue='#13657b'
red='#a43822'
gold='#d09236'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,(a,b)=plt.subplots(2,1,figsize=(10,6.1),layout='constrained',height_ratios=[1,1.15])
r=np.arange(121)/10
for d in (2,6,10):
    a.axvspan(d-.1,d+.1,color=gold,alpha=.32)
a.plot(r,np.array(ref,float),color=blue,lw=2,label='Nominal cone')
a.plot(r,np.array(load()['R4'],float),color=red,lw=2,label='Equal-volume alternative')
a.set(xlim=(0,12),ylim=(0,1.06),ylabel='Depth',xlabel='Radius (m)',xticks=np.arange(13))
a.set_title('A   Identical on every replicated collector footprint',loc='left',weight='bold')
a.legend(frameon=False)
x=np.linspace(.01,11.99,600)
X,Y=np.meshgrid(x,x)
Z=0
A=0
for i in (0,12):
    for j in (0,12):
        d=np.hypot(X-i,Y-j)
        Z=Z+np.maximum(0,1-d/12)
        A=A+.66*(Y-j)/d*np.maximum(0,1-abs(d-3)/3)
b.axis('off')
b.set_title('B   The same readings on a single horizontal line',loc='left',weight='bold')
for i,(z,title) in enumerate([(Z,'Radial cone'),(Z+A,'Transverse lobe')]):
    ax=b.inset_axes([.04+i*.39,.08,.33,.73])
    im=ax.imshow(z,origin='lower',extent=(0,12,0,12),vmin=.35,vmax=1.75,cmap='viridis')
    ax.set(title=title,xticks=[0,6,12],yticks=[0,6,12])
    ax.title.set_fontsize(10)
    ax.plot([0,12],[0,0],color=red,lw=2,clip_on=False)
fig.colorbar(im,cax=b.inset_axes([.79,.1,.02,.68]),label='Overlapping depth')
fig.savefig('evidence.png',dpi=180)
fig,ax=plt.subplots(figsize=(9,4.1),layout='constrained')
ang=np.arange(3)*2*np.pi/3
ax.add_patch(Circle((0,0),3,fill=False,color='#839399',ls='--'))
ax.plot([0,11.4],[0,0],color='#b7c6ce')
ax.scatter(np.arange(.6,12,1.2),np.zeros(10),s=75,color=blue,zorder=2)
for j,t in enumerate(ang):
    u,v=3*np.cos(t),3*np.sin(t)
    ax.plot([0,u],[0,v],color=red,lw=1.2)
    ax.scatter(u,v,s=93,color=red,zorder=3)
    ax.annotate(['0°','120°','240°'][j],(u,v),xytext=[(-7,10),(-35,4),(-35,-5)][j],textcoords='offset points')
ax.scatter(0,0,s=105,marker='*',color='black',zorder=4)
ax.text(4.4,2.12,'Ten radial stations',weight='bold',color=blue)
ax.text(4.4,1.60,'0.6 to 11.4 m, every 1.2 m')
ax.text(4.4,-1.47,'Three at 3 m, including one on the line',weight='bold',color=red)
ax.text(4.4,-2.00,'Circular openings, 0.20 m diameter')
ax.set(aspect='equal',xlim=(-3.6,12.4),ylim=(-3.35,3.35),xlabel='East (m)',ylabel='North (m)',xticks=[-3,0,3,6,9,12],yticks=[-3,0,3])
ax.set_title('T    Twelve collectors around an isolated head (star)',loc='left',weight='bold')
fig.savefig('layout.png',dpi=180)
