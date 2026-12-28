import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import csv
import numpy as np
from cycles import load
from contact import widths

plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
teal='#126879'
gold='#dd8b34'
ink='#182b3c'
with open('angles.csv') as f:
    angles=list(csv.DictReader(f))
at2={row['cell']:float(row['angle_deg']) for row in angles if (row['p'],row['q'])==('2','1')}
fig,ax=plt.subplots(1,2,figsize=(7.4,5.7))
for i,(_,_,tag,r,c,rows) in enumerate(x for x in load() if x[:2]==(2,1)):
    a=ax[i]
    wx,wy=widths(c,2),widths(r,2)
    for x,w in enumerate(wx):
        a.add_patch(Rectangle((x-w/2,-.5),w,6,color=gold))
    for y,w in enumerate(wy):
        a.add_patch(Rectangle((-.5,y-w/2),4,w,color=teal))
    for y,s in enumerate(rows):
        for x,bit in enumerate(s):
            if bit=='0':
                a.add_patch(Rectangle((x-wx[x]/2,y-wy[y]/2-.09),wx[x],wy[y]+.18,color=gold))
    for y in [0,3]:
        a.add_patch(Rectangle((-.4,y-.4),1.8,.8,fill=False,ls='--',color=ink,lw=1.3))
    a.set(aspect='equal',xlim=(-.6,3.6),ylim=(5.6,-.6),xticks=range(4),yticks=range(6))
    a.xaxis.tick_top()
    a.tick_params(length=0)
    for spine in a.spines.values():spine.set_visible(False)
    a.set_title(f'{tag}    {at2[tag]:.3f}°',weight='bold',color=ink,pad=12)
fig.text(.5,.044,'Teal rows  •  Orange columns  •  Dashed boxes mark the broad pairs',ha='center',color=ink)
fig.savefig('pair.png',dpi=170)
fig,(a,b)=plt.subplots(1,2,figsize=(9.5,3.8),layout='constrained')
for tag,color in [('A',teal),('B',gold)]:
    x=[int(z['p'])/int(z['q']) for z in angles if z['cell']==tag]
    y=[float(z['angle_deg']) for z in angles if z['cell']==tag]
    a.scatter(x,y,label=tag,s=22,color=color)
a.legend(frameon=False)
a.set(xlabel='Broad / narrow width',ylabel='Geometric limit (degrees)')
a.set_title('A   Matched cyclic histories',loc='left',weight='bold')
with open('mechanics.csv') as f:
    data=[z for z in csv.DictReader(f) if z['p']=='2' and z['q']=='1' and z['family']=='row']
for k,color in zip([0,.1,1,10],['#5c7695',teal,gold,'#9c3e21']):
    vals=[np.array([float(z['plus1pct']) for z in data if z['cell']==tag and float(z['k'])==k]) for tag in 'AB']
    b.plot([0,.01,.05,.1],(vals[1]-vals[0])*1e5,'o-',color=color,label=f'{k:g}',ms=4)
b.set(xlabel='Imposed strain',ylabel='Row derivative gap (B − A) × 10⁵')
b.set_title('B   Broad row weight raised by 1%',loc='left',weight='bold')
b.legend(frameon=False,title='κ',ncols=2)
fig.savefig('limits.png',dpi=170)
