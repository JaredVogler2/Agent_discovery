"""Plot the analytic circle gain and the most displaced inactive interval."""
from circle import analytic,optimum
from geometry import shapes
import numpy as np
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
with open('inactive.csv') as f:
    rows=list(csv.DictReader(f))
key=max(rows,key=lambda r:abs(float(r['center_degrees'])-float(r['start'])-90))
i=int(key['id'])
s=dict(shapes())[i]
print('plotted shape',i,'arc',key['start'],'center normal',key['center_degrees'])
fig,(a,b)=plt.subplots(1,2,figsize=(10.4,4.15),layout='constrained')
teal='#11665d'
red='#c14e21'
t=np.linspace(0,np.pi/2,451)
for e,color,ls in [(0,'#646e7e',':'),(.02,teal,'-'),(.05,'#6a5499','--')]:
    def gain(x):return 100*(1-analytic(x,e)/analytic(0,e))
    a.plot(np.degrees(t),[gain(x) for x in t],label=f'e = {e}',color=color,lw=2,ls=ls)
    if e==.02:a.plot(np.degrees(optimum(e)),gain(optimum(e)),'o',color=red)
a.set(xlabel='Normal angle from front (degrees)',ylabel='Reduction in force radius (%)',xlim=(0,90),xticks=range(0,91,15))
a.set_title('A   Unit circle',loc='left')
a.legend(frameon=False,loc='upper right')
a.spines[['top','right']].set_visible(False)
z=s.curve(np.linspace(0,2*np.pi,1025))[0]
b.plot(z.real,z.imag,color='#646e7e',lw=1.6)
for j in (0,180,90,270):
    p=s.curve(s.theta[j])[0]
    b.plot(p.real,p.imag,'o' if j%180==0 else 'x',color=teal if j%180==0 else '#333333',ms=8)
    b.annotate(f'{j}°',(p.real,p.imag),xytext={0:(9,-3),180:(-34,-3),90:(-4,8),270:(-8,-16)}[j],
               textcoords='offset points')
for r in rows:
    if int(r['id'])!=i:continue
    p=s.curve(np.linspace(float(r['left_theta']),float(r['right_theta']),50))[0]
    b.plot(p.real,p.imag,color=red,lw=6,solid_capstyle='butt')
b.set_title('B   Intervals adding no information',loc='left')
b.set(aspect='equal',ylim=(-1.28,1.28),xlim=(-1.45,1.4))
b.axis('off')
fig.savefig('figure.png',dpi=165)
