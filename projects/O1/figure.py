"""Field comparison in two views. Deterministic SVG from primary tables."""
import csv
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter

ink='#16344a'
gray='#475e70'
dev='#0d7393'
rep='#b24e16'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="945" height="584" viewBox="0 0 945 584">',
     '<title>Minimum acceleration of reported cyclone latitude tracks</title>',
     '<rect width="945" height="584" fill="white"/>']

def label(x,y,s,size=14,color=ink,anchor='start',weight=400):
    out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{weight}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{s}</text>')
def line(x,y,a,b,c='#d7e2e6',w=1):
    out.append(f'<line x1="{x:.3f}" x2="{a:.3f}" y1="{y:.3f}" y2="{b:.3f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c,r=4):
    out.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')

data=[]
for tag,c in [('development',dev),('reserved',rep)]:
    data.extend((r,c) for r in csv.DictReader(open(tag+'_results.csv')) if r['case']=='main')
label(24,34,'How much does the whole track add?',23,weight=700)
label(24,60,'Minimum peak latitude acceleration in degrees per (6 h)². The main intervals include both agency estimates plus 0.05°.',14,gray)
label(24,105,'A    All storm runs',18,weight=700)
label(480,105,'B    Four informative runs',18,weight=700)
X=lambda t:80+280*float(t)
Y=lambda a:486-280*float(a)
for i in range(7):
    v=i/5
    line(X(0),Y(v),X(1.25),Y(v))
    line(X(v),Y(0),X(v),Y(1.25))
    label(X(v),509,f'{v:.1f}',13,gray,'middle')
    label(66,Y(v)+5,f'{v:.1f}',13,gray,'end')
line(X(0),Y(0),X(1.25),Y(1.25),ink)
label(80,130,'Whole-track lower bound',14)
label(253,535,'Strongest triple bound T',14,anchor='middle')
for r,c in data:
    x=X(Q(r['T']))
    y=Y(Q(r['A_low']))
    if c==dev:dot(x,y,c,3.6)
    else:out.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="5.4" fill="none" stroke="{c}" stroke-width="1.6"/>')
dot(57,561,dev)
label(69,566,'2016–2019  (86)',14,dev)
out.append(f'<circle cx="238" cy="561" r="5.4" fill="none" stroke="{rep}" stroke-width="1.6"/>')
label(251,566,'2020–2023  (65)',14,rep)
label(480,131,'Each row starts at T and ends at the whole-track bracket.',14,gray)
G=lambda v:492+400*float(v)/.18
for j in range(7):
    t=.03*j
    line(G(t),173,G(t),486)
    label(G(t),508,f'{t:.2f}',13,gray,'middle')
for i,(sid,name) in enumerate([('2019231N13135','Bailu 2019'),('2019278N16165','Hagibis 2019'),
                               ('2022221N24149','Meari 2022'),('2023201N13134','Doksuri 2023')]):
    r,c=next(z for z in data if z[0]['sid']==sid)
    y=205+82*i
    t,e,a,b=[Q(r[k]) for k in ['T','E_low','A_low','A_high']]
    line(G(0),y,G(e-t),y,ink,9)
    line(G(e-t),y,G(a-t),y,c,9)
    line(G(a-t),y,G(b-t),y,gray,1.5)
    for v in [a-t,b-t]:line(G(v),y-9,G(v),y+9,ink,2)
    label(491,y-21,name+'   ·   T = '+f'{float(t):.3f}',14,c,weight=700)
    label(899,y-21,'Meets both criteria' if r['material']=='yes' else 'Below 20% gain',13,gray,'end')
label(692,534,'Increase above T',14,anchor='middle')
line(490,560,520,560,ink,8)
label(530,565,'Shared positions',14)
line(681,560,696,560,dev,8)
line(696,560,711,560,rep,8)
label(720,565,'Continuous velocity',14)
Path('figure.svg').write_text('\n'.join(out+['</svg>'])+'\n')
