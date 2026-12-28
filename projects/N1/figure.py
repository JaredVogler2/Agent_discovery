"""Descriptive counts for the new-seed directional simulations only."""
from simulate import ROOT
from collections import Counter
import csv

totals=Counter()
with (ROOT/'ellipse_summary.csv').open() as fp:
    for row in csv.DictReader(fp):
        if row['anisotropic']=='1':
            totals[row['method'],int(row['sources'])]+=int(row['reject'])
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 970 414">',
     '<rect width="970" height="414" fill="white"/>',
     '<g font-family="sans-serif" fill="#15304e">']

def text(x,y,s,size=14,weight=400,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')

text(25,38,'When travel speed depends on direction',25,680)
text(25,65,'Exclusions of one origin in the second synthetic experiment, with 24 equally spaced receivers',16)
cols=[(250,'One true origin · 400 trials','#af4825'),(623,'Two true origins · 1,200 trials','#04776d')]
for k,(x,headline,color) in enumerate(cols,1):
    text(x,106,headline,17,600)
    for j in range(5):
        pos=x+70*j
        svg.append(f'<path d="M{pos} 119 v218" stroke="#d1d9dd"/>')
        text(pos,357,f'{j*25}%',12,400,'middle')
    for j,(key,label) in enumerate([('iso20','Radial ±20 s'),('iso140','Radial ±140 s'),
                                    ('harmonic','Elliptical ±20 s'),('antipodal','Diameter test ±20 s'),
                                    ('union','Either test ±20 s')]):
        top=127+44*j
        count=totals[key,k]
        if k==1:
            text(220,top+17,label,16,600 if j==4 else 400,'end')
        w=280*count/(400 if k==1 else 1200)
        svg.append(f'<rect x="{x}" y="{top}" width="{w:.3f}" height="23" fill="{color}"/>')
        text(x+w+6,top+17,count,14,600)
text(25,393,'The diameter test assumes the origin is at least half the array radius from center. All data are simulated.',14)
(ROOT/'ellipse.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
