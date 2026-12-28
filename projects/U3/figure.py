import csv
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
def rows(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))
d=[r for r in rows('summary') if r['start']=='2016' and r['end']=='2025' and r['code']!='000000']
short=['Mining & logging','Construction','Durable goods','Nondurable goods','Wholesale','Retail','Transport & utilities','Information','Finance & insurance','Real estate & rental','Professional & business','Private education','Health & social care','Arts & recreation','Accommodation & food','Other services','Federal','State/local education','Other state/local']
labels={r['code']:n for r,n in zip(d,short,strict=True)}
d.sort(key=lambda x:-int(x['joint'])/int(x['hires']))
s={(r['period'],r['code']):float(r['sharp_pct']) for r in rows('stress')}
fig,(a,b)=plt.subplots(1,2,figsize=(10,6.7),gridspec_kw={'width_ratios':[1.45,1]})
fig.subplots_adjust(left=.198,right=.975,top=.783,bottom=.16,wspace=.38)
blue='#155782'
red='#bb492a'
gold='#916305'
for axis in (a,b):
    axis.spines[['top','bottom','left','right']].set_visible(False)
    axis.set_axisbelow(True)
    axis.grid(axis='x',color='#e3e7e9')
    axis.set_xticks([0,5,10,15])
    axis.set_xlim(-.5,16)
    axis.xaxis.set_major_formatter(PercentFormatter(100,0))
    axis.tick_params(length=0,labelsize=9,pad=5)
    axis.set_xlabel('Minimum share of all hires',fontsize=10,labelpad=9)
a.set_yticks(range(len(d)),[labels[r['code']] for r in d])
a.invert_yaxis()
a.set_ylim(len(d)-.3,-.7)
for i,r in enumerate(d):
    x,y=[int(r[k])*100/int(r['hires']) for k in ('individual','joint')]
    a.plot([x,y],[i,i],color='#9cb6c4',lw=2)
    a.scatter(y,i,color=blue,s=32,label='Joint' if i==0 else None,zorder=3)
    a.scatter(x,i,color='white',edgecolor=red,s=15,label='Separate' if i==0 else None,zorder=4)
a.set_title('Nominal levels, 2016–25',fontsize=12,loc='left',pad=32,fontweight='bold')
a.legend(ncol=2,loc='lower left',bbox_to_anchor=(-.04,.995),frameon=False,fontsize=9)
periods=['early','shock','late','omission','full']
for k,(c,color) in enumerate([('230000',blue),('710000',gold)]):
    b.barh([i+(k-.5)*.33 for i in range(5)],[s[p,c] for p in periods],height=.29,
           color=color,label=labels[c])
b.set_yticks(range(5),['2016–19','2020–21','2022–25','Omit 2020–21','2016–25'])
b.invert_yaxis()
b.set_title('Sharp stress bounds',fontsize=12,loc='left',pad=32,fontweight='bold')
b.legend(ncol=2,loc='lower left',bbox_to_anchor=(-.16,.998),columnspacing=1,handlelength=1,frameon=False,fontsize=9)
fig.text(.035,.95,'How much hiring escapes both vacancy snapshots?',fontsize=17,fontweight='bold',color='#162e3d')
fig.text(.035,.906,'Adjacent stocks shared across months  •  Full timing flexibility  •  Up to 10% unmatched per month',fontsize=11)
fig.text(.035,.03,'Source — BLS JOLTS, unadjusted. Stress allows each level to vary by ±10% plus 500 people. Bounds depend on assumptions.',fontsize=9)
fig.savefig('bounds.png',dpi=180)
