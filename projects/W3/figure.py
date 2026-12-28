"""Plot the registered angular bounds and an example tube geometry."""
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

with open('sensitivity.csv') as f:
    a=[r for r in csv.DictReader(f) if float(r['epsilon'])==.5]
with open('offset-limits.csv') as f:
    b=[r for r in csv.DictReader(f) if float(r['epsilon'])==.5]
assert len(a)==len(b)==7 and all(x['theta']==y['theta'] for x,y in zip(a,b))
navy,teal,rust,pale='#18334b','#097a73','#b64d2e','#dfebf1'
plt.rcParams.update({'font.size':10,'text.color':navy,'axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy})
fig,(l,r)=plt.subplots(1,2,figsize=(11,4.3),layout='constrained',gridspec_kw={'width_ratios':[1,1.2]})
for ax in (l,r):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0)
    ax.set_axisbelow(True)
for y,start,caption in [(2,0,'A    Shared port'),(1,-60,'B    Fixed midpoint')]:
    l.plot([-90,180],[y,y],color=pale,lw=23,solid_capstyle='butt')
    for off,x,s,c in [(.09,0,30,rust),(-.09,start,150,teal)]:
        l.plot([x,x+s],[y+off,y+off],color=c,lw=2,marker='o',ms=7)
        l.plot([x+s/2],[y+off],marker='|',color=navy,ms=12)
    l.text(-90,y+.32,caption,weight='bold')
    l.text(15,y+.20,'30°',color=rust,ha='center')
    l.text(start+75,y-.32,'150°',color=teal,ha='center')
l.set(xlim=(-100,190),ylim=(.45,2.58),xticks=[-60,0,30,90,150],yticks=[],xlabel='Port position at 1 kHz (mm)')
l.set_xticklabels([f'{i*343/360:.1f}' for i in l.get_xticks()])
l.set_title('Two complementary layouts',loc='left',pad=12,weight='bold')
for arr,key,label,c,style in [(a,'single','Repeated spacing',navy,'o-'),(b,'shared','A   Shared port',rust,'x--'),(b,'centered','B   Fixed midpoint',teal,'s-')]:
    r.plot([float(x['theta']) for x in arr],[float(x[key]) for x in arr],style,
           label=label,color=c,lw=1.9,ms=6,markerfacecolor='white',markeredgewidth=1.6)
r.grid(axis='y',color=pale)
r.set(xticks=[5,15,30,45,60,75,90],xlabel='Short spacing phase (degrees)',ylabel='Largest indistinguishable absorption gap',ylim=(0,.86))
r.legend(frameon=False)
r.set_title('Worst case at 0.5° error per run',loc='left',pad=12,weight='bold')
fig.savefig('figure.png',dpi=160)
