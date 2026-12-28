"""Render exact half-year deletion witnesses and registered schedule gains."""
import csv
from fractions import Fraction as F
from pathlib import Path
rows=list(csv.DictReader(open('raw.csv')))
season=list(csv.DictReader(open('seasonal.csv')))
ink='#18304a'
teal='#057268'
rust='#ae4622'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="850" height="520" viewBox="0 0 850 520">',
     '<rect width="850" height="520" fill="white"/><g font-family="DejaVu Sans,sans-serif">']
def text(x,y,s,size=14,color=ink):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{s}</text>')
def line(x,y,u,v,color=ink,width=1):
    svg.append(f'<path d="M{x},{y} L{u},{v}" stroke="{color}" stroke-width="{width}"/>')
text(24,34,'Two lost visits can favor different worst cases',23)
text(24,62,'Half-year separations. Filled dots are retained observations and crosses are losses.')
for k,Y in enumerate([3,6]):
    base=24+415*k
    vals=[r for r in rows if int(r['Y'])==Y and r['quarters']=='2' and r['k']=='2']
    r=min(vals,key=lambda r:F(r['minimum']))
    text(base,101,f'{Y} years, worst split {Y-int(r["u"])} + {Y-int(r["v"])}',17)
    for j,field in enumerate(['early_years','late_years']):
        y=135+j*34
        text(base,y+5,['Early','Late'][j])
        kept=set(map(int,r[field].split()))
        for year in range(Y):
            x=base+84+year*47+23*j
            if year in kept:
                svg.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{teal}"/>')
            else:
                line(x-6,y-6,x+6,y+6,rust,3)
                line(x-6,y+6,x+6,y-6,rust,3)
    text(base,205,'Minimum information per squared contrast = '+r['minimum'],13)
line(24,228,824,228,'#ced8df')
text(24,260,'Gain from changing the separation, with one visit lost',18)
text(24,284,'Worst-case information gain over a half-year separation, circular orbit (%)',14)
for t in range(4):
    y=455-42*t
    line(60,y,808,y,'#c5cdd3')
    text(35,y+5,str(t))
for r in season:
    if r['k']!='1':continue
    i=int(r['Y'])
    x=72+68*(i-2)
    h=4200*float(r['gain'])
    svg.append(f'<rect x="{x}" y="{455-h}" width="39" height="{h}" fill="{teal}"/>')
    text(x+9,476,str(i))
text(385,505,'Years')
Path('figure.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
