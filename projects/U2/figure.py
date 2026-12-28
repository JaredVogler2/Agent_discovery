"""Figure 1 using released aggregate summaries."""
from analyze import read
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

plt.rcParams.update({'font.size':10,'text.color':'#18334b','axes.labelcolor':'#18334b','xtick.color':'#18334b','ytick.color':'#18334b'})
fig,(l,r)=plt.subplots(1,2,figsize=(10.8,4),layout='constrained')
navy,teal,rust='#18334b','#097a73','#b64d2e'
for a in (l,r):
    a.spines[:].set_visible(False)
    a.tick_params(length=0)
    a.grid(axis='x',color='#e3e8ed',lw=.8)
    a.set_axisbelow(True)
labels=[]
for i,(era,k) in enumerate([('early',0),('dev',0),('dev',1),('hold',0)]):
    rows=read(era+'-spacing')
    row=[x for x in rows if x['gap']=='seven'][k]
    n=int(row['n'])
    others=sum(int(x['n']) for x in rows if x['gap']=='other' and x['period']==row['period'])
    frac=n/(n+others)
    l.barh(3-i,frac,color=teal if i<2 else rust,height=.47)
    l.text(frac+.02,3-i,f'{frac:.1%}',va='center',weight='bold')
    labels.append(row['period'].replace('-','–'))
l.set(yticks=range(4),yticklabels=labels[::-1],xlim=(0,1.24),xticks=[0,.25,.5,.75,1],xlabel='Share of pairs with valid dates')
l.xaxis.set_major_formatter(PercentFormatter(1))
l.set_title('A   Starts exactly seven days apart',loc='left',pad=20,weight='bold')
r.set_title('B   First-week excess and allowances',loc='left',pad=20,weight='bold')
for i,era in enumerate(['dev','early']):
    row=read(era+'-results')[0]
    obs,bias,total=[float(row[x])*30 for x in ['mean','bias','total']]
    r.barh(i,bias,height=.22,color=navy,label='Calendar' if i else None)
    r.barh(i,total-bias,left=bias,height=.22,color='#8bbcb8',label='Sampling' if i else None)
    r.scatter([obs],[i],s=55,color=rust,label='Observed' if i else None)
    r.text(obs+.045,i,f'{obs:.2f}',va='center',weight='bold')
    r.text(total,i-.22,f'{total:.2f}',va='center',ha='center')
r.text(0,-1,'No eligible chains',color=rust,weight='bold',va='center')
r.set(xlim=(0,1.12),ylim=(-1.35,1.78),yticks=[-1,0,1],yticklabels=['2006–11','2001–05','1998–00'],xlabel='Capped entries per week')
r.legend(loc='upper left',frameon=False,ncol=3,fontsize=9,handlelength=1.2)
fig.savefig('figure.png',dpi=160)
