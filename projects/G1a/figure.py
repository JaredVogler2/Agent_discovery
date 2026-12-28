"""Display the primary sign reversal and its scheduled visit days."""
from collections import Counter
import csv
from fractions import Fraction as F
from pathlib import Path
from prepare import VISITS,midpoint

ink='#203570'
actual='#007064'
observed='#b84316'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="500" viewBox="0 0 900 500">',
     '<rect width="900" height="500" fill="white"/><g font-family="DejaVu Sans,sans-serif">']
def text(x,y,s,size=14,color=ink):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">{s}</text>')
def line(x,y,X,Y,color,width=1):
    svg.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{color}" stroke-width="{width}"/>')
def xpos(t):
    return 98+8*t

text(22,34,'A shift toward later flowering appears earlier after sampling',23)
text(22,60,'Active head fraction reconstructed from midpoint dates. Orange dots mark simulated visits.',16)
daily=list(csv.DictReader(open('date_counts.csv')))
annual=list(csv.DictReader(open('annual.csv')))
for n,(y,schedule) in enumerate([('2005','late'),('2006','early')]):
    base=209+184*n
    counts=Counter()
    total=0
    for r in daily:
        if r['year']!=y:continue
        a,b=midpoint(tuple(int(r[k]) for k in ['start_min','start_max','end_min','end_max']))
        c=int(r['heads'])
        total+=c
        for i in range(a,b+1):
            counts[i]+=c
    data=next(r for r in annual if r['year']==y and r['schedule']==schedule)
    text(20,base-73,y,19)
    text(20,base-51,schedule,14)
    for day,name in [(0,'Jun 1'),(30,'Jul 1'),(61,'Aug 1'),(91,'Aug 31')]:
        x=xpos(day)
        line(x,base-125,x,base,'#c2cad5')
        text(x-12,base+22,name,13)
    line(xpos(0),base,xpos(91),base,'#a4afbc')
    for i in range(92):
        x=xpos(i)
        level=base-120*counts[i]/total
        line(x,base,x,level,'#a4dcd1',7)
        if i in VISITS[schedule]:
            svg.append(f'<circle cx="{x}" cy="{level}" r="4.5" fill="{observed}"/>')
    for field,color in [('reference',actual),('weighted',observed)]:
        x=xpos(float(F(data[field])))
        line(x,base-123,x,base,color,3)
    text(580,base-96,'Full calendar  '+format(float(F(data['reference'])),'.2f')+' d',15,actual)
    text(580,base-73,'Visit estimate  '+format(float(F(data['weighted'])),'.2f')+' d',15,observed)
text(44,453,'Centroid shifts',16)
text(208,453,'+0.53 days in the reconstructed calendar',15,actual)
text(550,453,'−5.36 days after monthly weighting',15,observed)
text(44,481,'Each vertical line marks a centroid in days since June 1. Both panels use the same 0 to 100% scale.',14)
Path('figure.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
