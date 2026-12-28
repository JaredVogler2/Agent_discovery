"""Generate the exact two-percent release example diagram."""
from pathlib import Path
from support import rounded
from family import column_support

hs=column_support(18,122,2,3)
assert hs[:4]==[68,100,102,128]
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="314" viewBox="0 0 800 314">',
     '<rect width="800" height="314" fill="white"/>',
     '<g font-family="DejaVu Sans, sans-serif" fill="#20354b">']
def label(x,y,s,fontsize=15,center=False):
    anchor='middle' if center else 'start'
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fontsize}">{s}</text>')
def pos(h):
    return 80+640*(h/2196*100-2.5)/3
label(24,29,'A published Gini of 0.04 fails the 2% share constraint',21)
for i in (3,4,5):
    l=pos((i-.5)*2196/100)
    fill='#f6e5cf' if i==4 else '#e2f1ec'
    svg.append(f'<rect x="{l}" y="48" width="{640/3}" height="206" fill="{fill}"/>')
    label(l+320/3,71,f'{i/100:.2f}',18,True)
    label(l,277,f'{(i-.5)/100:.3f}',14,True)
label(720,277,'0.055',14,True)
label(400,303,'Unrounded Gini H / 2196',16,True)
for i,(lo,hi,txt,yy) in enumerate(((2,3,'Lowest share rounds to 2%',121),(0,6,'Without the share constraint',214))):
    label(96,yy-16,txt)
    vals=[v for v in column_support(18,122,lo,hi) if rounded(v,2196,100) in (3,4,5)]
    for v in vals:
        color='#b24117' if v==98 else '#156755'
        svg.append(f'<circle cx="{pos(v)}" cy="{yy}" r="4" fill="{color}"/>')
    if i==0:
        label(pos(68),yy+22,'68',14,True)
        label(pos(101),yy+22,'100, 102',14,True)
    else:
        label(pos(98),yy+23,'98',14,True)
svg.append('</g></svg>')
Path('figure.svg').write_text('\n'.join(svg)+'\n')
