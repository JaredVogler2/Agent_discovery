"""Two views of date assignment effects, using only saved CSV data."""
from fractions import Fraction
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import math

def rows(name):
    with open(name) as f:
        return list(csv.DictReader(f))

fig,(a,b)=plt.subplots(1,2,figsize=(10,3.75),layout='constrained')
for ax in a,b:
    ax.spines[['top','right']].set_visible(False)
    ax.grid(axis='y',color='#dce2e8',linewidth=.7)
    ax.set_axisbelow(True)
    ax.set_xlabel('Nonreference stations, m')
s=rows('stress.csv')
for k,col in [('F','#b54014'),('R','#117268')]:
    for cap,style in [('inf','-'),('1','--')]:
        if k=='R' and cap=='1': continue
        sub=[r for r in s if r['schedule']==k and r['medium']=='direct' and r['cap_ms_day']==cap]
        a.plot([int(r['m']) for r in sub],[float(Fraction(r['low_ms'])) for r in sub],
               style,color=col,linewidth=1.6,marker='^' if cap=='1' else None,markersize=4,label=k+(' free' if cap=='inf' else ' capped'))
a.axhline(4,color='#22293b',ls=':',label='4 ms threshold')
a.set_yscale('log')
a.set_ylim(1e-7,65)
a.set_title('A   Direct arrivals, 1% slowness change',loc='left',size=12)
a.set_ylabel('Minimum discrepancy δ (ms)')
a.legend(loc='lower left',fontsize=8,ncol=2)
s=rows('growth.csv')
m=[int(r['m']) for r in s]
upper=[float(r['K_upper_per_m_pow_m']) for r in s]
lower=[float(r['K_lower_per_m_pow_m']) for r in s]
b.fill_between(m,lower,upper,color='#e6eef8')
b.plot(m,upper,color='#345d97',label='Universal upper bound')
b.plot(m,lower,color='#117268',lw=.8,marker='.',label="D and D′ lower bound")
b.axhline(math.e,color='#22293b',ls=':',label="Limit e")
b.set_xscale('log',base=2)
b.set_xticks([2,8,32,128,512,1024],['2','8','32','128','512','1024'])
b.set_ylim(1.1,3.7)
b.set_ylabel('Schedule ratio K / m$^m$')
b.set_title('B   Extremes across date permutations',loc='left',size=12)
b.legend(fontsize=8,loc='lower right')
fig.savefig('schedule.png',dpi=180)
