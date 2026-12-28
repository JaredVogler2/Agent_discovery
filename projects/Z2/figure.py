import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle

fig, axes = plt.subplots(2,3, figsize=(10.4,5.8), gridspec_kw={'height_ratios':[1,1.24]})
blue, orange, red = '#20649b','#d58127','#a32b42'
rho=.5
for ax,a,name in zip(axes[0],[.6,.8,.9],['Ambiguous','Tangent','Separated']):
    h=a*(1-rho**2)/(1-a**2*rho**2)
    R=rho*(1-a*a)/(1-a**2*rho**2)
    for u,r,color,label in [(0,rho,blue,'b'),(-h,R,orange,'c')]:
        ax.add_patch(Circle((u,0),r,fc=color+'35',ec=color,lw=2))
        ax.text(u-(.08 if label=='c' and a==.6 else 0),0,label,ha='center',va='center',color='black')
    ax.set(xlim=(-1.1,.6),ylim=(-.6,.6),aspect='equal',title=f'{name}   a = {a}')
    ax.axis('off')
b=np.loadtxt('boundary.txt',skiprows=3)
m=np.loadtxt('magnitude.txt',skiprows=1)
ax=axes[1,0]
for data,y,label,col in [(b,3,'Complex',blue),(m,4,'Magnitude',orange)]:
    ax.loglog(data[:,2],data[:,y],'.-',color=col,label=label)
ax.set(xlabel='First wheel gap',ylabel='Maximum ratio gap',title='Tangent families')
ax.legend(frameon=False)
with open('scores.csv') as f:
    rows=[r for r in csv.DictReader(f) if r['group']=='all']
for ax,mode,title in zip(axes[1,1:],['slip','drift'],['Known slip','Known slip + gain drift']):
    table=[r for r in rows if r['mode']==mode]
    y=np.arange(len(table))
    good=np.array([int(r['certified'])-int(r['wrong']) for r in table])/10.24
    bad=np.array([int(r['wrong']) for r in table])/10.24
    ax.barh(y,good,color=blue,label='Right')
    ax.barh(y,bad,left=good,color=red,label='Wrong')
    ax.set(yticks=y,yticklabels=['Co','Counter','a=.1','a=.8','a=.9','Random'],xlim=(0,100),
           xlabel='% of all labels called',title=title)
    ax.invert_yaxis()
    if mode=='drift':
        ax.legend(loc='upper center',bbox_to_anchor=(.5,-.27),ncol=2,frameon=False)
for ax in axes[1]:
    ax.spines[['top','right']].set_visible(False)
fig.tight_layout(pad=1.15)
fig.savefig('summary.png',dpi=160)
