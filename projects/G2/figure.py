"""Illustrate the two analytical schedule families for p=10."""
from study import direct_ticks
from pathlib import Path
svg = ['<svg width="860" height="440" viewBox="0 0 860 440" xmlns="http://www.w3.org/2000/svg">',
       '<rect width="860" height="440" fill="white"/>',
       '<g font-family="DejaVu Sans,sans-serif" fill="#1e334b">']
def label(x,y,s,size=15,bold=False):
    weight = 'bold' if bold else 'normal'
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}">{s}</text>')

label(24,32,'A one-tick change in exposure can switch the period decision',22,True)
label(24,58,'Transit starts at zero, duration one tick. The mask repeats every 110 ticks.')
for k,starts in enumerate([(0,2,9),(0,2,10)]):
    x=25+420*k
    label(x,102,['A   Alias resolved','B   Alias created'][k],19,True)
    for j,w in enumerate(starts):
        label(x+150+65*j,134,'t = '+str(w))
    for e in (1,2):
        y=154+(e-1)*130
        label(x,y+18,'e = '+str(e),15,True)
        rec=[]
        for m,p in enumerate((10,11)):
            label(x+65,y+18+m*33,'p = '+str(p))
            row=[direct_ticks(p,0,1,e)[w%p] for w in starts]
            rec.append(row)
            for j,z in enumerate(row):
                col='#087573' if z else '#e4ebf2'
                svg.append(f'<rect x="{x+145+65*j}" y="{y+33*m}" width="55" height="27" rx="3" fill="{col}"/>')
                color='#ffffff' if z else '#1e334b'
                svg.append(f'<text x="{x+167+65*j}" y="{y+19+33*m}" fill="{color}">{z}</text>')
        label(x+65,y+87,'Alias' if rec[0]==rec[1] else 'Distinguishable',16,True)
label(25,416,'Cells count the in-transit ticks in each exposure. The three columns are observed exposure starts.',14)
svg.append('</g></svg>')
Path('figure.svg').write_text('\n'.join(svg)+'\n')
