"""Development and held-out recovery with held-out stress comparisons."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def get(phase):
    with open(phase+'_summary.csv') as f:
        return {(r['perturb'],r['score'],r['decoder'],r['split']):r for r in csv.DictReader(f)}

dev=get('dev')
test=get('test')
def value(table,scenario,score,decoder,group='all'):
    r=table[scenario,score,decoder,group]
    return 100*int(r['hits'])/int(r['injected'])
omits=sorted(set(g for p,k,d,g in test if g.startswith('omit')))
scenarios=['base','mix','filter','lon','lat']
fig,(a,b)=plt.subplots(1,2,figsize=(10.6,4),layout='constrained')
colors=['#64748b','#d45b23','#186e67']
for index,(k,label,color) in enumerate(zip('VFS',['Vector','Frozen','Subspace'],colors)):
    vals=[value(t,'base',k,d) for t in (dev,test) for d in ('Raw','Plane')]
    a.bar(np.arange(4)+(index-1)*.26,vals,width=.24,label=label,color=color)
    for j,decoder in enumerate(('Raw','Plane')):
        axis=2+j+(index-1)*.26
        z=[value(test,'base',k,decoder,group) for group in omits]
        a.plot([axis,axis],[min(z),max(z)],'-',color='#131c2e',lw=1.3)
for j,(decoder,color) in enumerate(zip(('Raw','Plane'),('#186e67','#334574'))):
    data=[value(test,p,'S',decoder) for p in scenarios]
    b.bar(np.arange(5)+(j-.5)*.36,data,width=.34,label=decoder,color=color)
for ax in (a,b):
    ax.spines[['right','top']].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color='#dce3f0')
    ax.set_ylim(0,118)
    ax.set_yticks(range(0,101,20))
    ax.legend(frameon=False,fontsize=9,ncol=3,loc='upper left')
    ax.set_ylabel('Correct station and signed shift (%)')
a.set_xticks(range(4),['Dev\nRaw','Dev\nPlane','Held out\nRaw','Held out\nPlane'])
a.set_title('A   Unperturbed injections',loc='left')
b.set_xticks(range(5),['Base','Mix','Z filter','Longitude','Latitude'],fontsize=9)
b.set_title('B   Held-out subspace decisions',loc='left')
fig.savefig('recovery.png',dpi=180)
