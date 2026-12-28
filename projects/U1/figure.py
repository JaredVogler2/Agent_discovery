"""Overview of cross-load calls. Clock positions follow the CWRU table labels."""
import csv,os
os.environ.setdefault('MPLCONFIGDIR','/tmp/u1-mpl')
os.environ.setdefault('XDG_CACHE_HOME','/tmp/u1-mpl')
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
from matplotlib.patches import Rectangle

states={'called':('#00695e','white'),'both':('#f6cc6c','#252b33'),'neither':('#fce9b9','#252b33'),
        'no anchor':('#dce5f2','#252b33'),'excluded':('#eeeeee','#727272')}
keys=[]
data={}
for p in (0,1):
    with open(f'calls{p}.csv') as f:rows={r['id']:r for r in csv.DictReader(f) if r['scenario']=='main'}
    with open(f'runs{p}.csv') as f:
        for r in csv.DictReader(f):
            k,hp=r['label'].split('_')
            if k not in keys:keys.append(k)
            c=rows.get(r['id'])
            if not c:state='excluded'
            elif c['shared']=='0':state='no anchor'
            elif c['companion']!='-':
                assert c['companion']==k[0]
                state='called'
            elif c['I3'] and c['O2']:state='both'
            else:state='neither'
            data[k,int(hp)]=state

keys=sorted(keys,key=lambda k:('IOB'.index(k[0]),k))
fig,ax=plt.subplots(figsize=(7.4,6.3))
ax.set(xlim=(-1.35,4),ylim=(len(keys)+.6,-1.5))
ax.set_axis_off()
for index,key in enumerate(keys):
    ax.text(-.13,index+.5,key,va='center',ha='right',fontsize=10)
    for j in range(4):
        state=data[key,j]
        color,ink=states[state]
        ax.add_patch(Rectangle((j,index),1,1,facecolor=color,edgecolor='white',lw=1.4))
        ax.text(j+.5,index+.5,state,ha='center',va='center',fontsize=10,color=ink)
for j in range(4):
    ax.text(j+.5,-.36,f'{j} hp',ha='center',fontsize=10)
for x,title in [(1,'Development'),(3,'Confirmation')]:
    ax.text(x,-1.02,title,ha='center',weight='bold',fontsize=12)
ax.plot([2,2],[-.65,13],color='#153344',lw=1.2)
fig.subplots_adjust(left=.03,right=.98,bottom=.02,top=.97)
fig.savefig('panel.png',dpi=130)
