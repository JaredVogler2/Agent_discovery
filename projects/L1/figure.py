"""Draw paired weekly counts, explicitly marking the post hoc comparator."""
import csv
from retrieve import HOME, WEEKS

with (HOME/'weekly.csv').open() as fp:
    rows = {(r['kind'],r['week']):r for r in csv.DictReader(fp) if r['null']=='0'}
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 520">',
       '<rect width="960" height="520" fill="#fff"/>',
       '<g font-family="sans-serif" fill="#172540">']

def text(x,y,t,size=14,weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}">{t}</text>')

text(28,37,'Signed slips recovered despite any one label substitution',25,650)
text(28,64,'Counts per 40 simulated displacements on 20 balancing authorities in each 2024 week',16)
palette = {'J1':'#036e71','L1':'#b15520','C1':'#666e86'}
for i,(k,title) in enumerate(zip(palette,('Hamming','Fraction vote','Count vote (post hoc)'))):
    x = 30+i*245
    svg.append(f'<rect x="{x}" y="84" width="20" height="12" fill="{palette[k]}"/>')
    text(x+29,96,title)
for kind,x,title in [('raw',110,'As published'),('coarse',555,'Rounded to 100 MW')]:
    text(x,136,title,18,650)
    for j in range(5):
        pos = x+j*75
        svg.append(f'<path d="M{pos} 154 v315" stroke="#d3dce7"/>')
        text(pos-6,486,10*j,12)
    for i,w in enumerate(WEEKS[2:]):
        y = 160+i*52
        text(x-66,y+23,w)
        for j,(k,color) in enumerate(palette.items()):
            val = int(rows[kind,w][k])
            top = y+j*14
            svg.append(f'<rect x="{x}" y="{top}" width="{val*7.5}" height="11" fill="{color}"/>')
            text(x+val*7.5+5,top+10,val,12)
text(28,509,'Dates are month-day in UTC. Source data from U.S. Energy Information Administration, EIA-930.',13)
(HOME/'weekly.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
