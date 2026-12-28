import os,csv
os.environ.setdefault('MPLCONFIGDIR','/tmp/t1-plot')
os.environ.setdefault('XDG_CACHE_HOME','/tmp/t1-plot')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime,timedelta
import matplotlib.dates as dates
fig,(ax,bx)=plt.subplots(2,1,figsize=(8.4,5.1),height_ratios=[1.1,1])
fig.subplots_adjust(left=.16,right=.95,top=.89,bottom=.11,hspace=.60)
with open('witness.csv') as f:rows=list(csv.DictReader(f))
ts=[datetime(2018,6,1)+timedelta(hours=int(r['start'])) for r in rows]
colors=['#974400' if int(r['pickups'])>int(r['deliveries']) else '#15677c' for r in rows]
ax.bar(ts,[int(r['combined']) for r in rows],width=.25,color=colors)
ax.set_xlim(datetime(2018,6,1),datetime(2018,7,1))
ax.xaxis.set_major_locator(dates.DayLocator(bymonthday=[1,5,10,15,20,25]))
ax.xaxis.set_major_formatter(dates.DateFormatter('%b %d'))
ax.set_title('One truck at 120 handlings per hour • 15 disjoint windows',loc='left')
ax.set_ylabel('Exception units')
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color='#974400',label='More pickups'),Patch(color='#15677c',label='More deliveries')],frameon=False,loc='upper right',bbox_to_anchor=(1.08,1.10))
ax.set_ylim(0,117)
labels=['Handling only','One interval','Disjoint intervals','Hourly inventory LP']
v=[57,77,544,544]
bx.barh(labels,v,color=['#838f9e','#838f9e','#15677c','#15677c'],height=.7)
bx.invert_yaxis()
bx.set_xlim(0,1000)
bx.axvline(916,color='#974400',ls='--')
bx.set_title('Minimum exceptions implied by each test',loc='left')
bx.text(895,1.6,'Budget 916',ha='right',va='center',color='#974400')
for i,count in enumerate(v):bx.text(count+13,i,str(count),va='center')
for axis in [ax,bx]:axis.spines[['top','right']].set_visible(False)
fig.savefig('windows.png',dpi=150)
