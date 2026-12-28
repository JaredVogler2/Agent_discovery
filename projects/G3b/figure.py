"""Exact illustration of one half-filled complementary pair on 32 sites."""
from math import sin,cos,pi
from pathlib import Path
from verify import complementary,gaps,direct

A,B=complementary(16,4)
assert direct(A,32)==direct(B,32)
svg=['<svg width="840" height="480" viewBox="0 0 840 480" xmlns="http://www.w3.org/2000/svg">',
     '<rect width="840" height="480" fill="white"/>',
     '<g font-family="DejaVu Sans,sans-serif" fill="#163047">']
def label(x,y,s,size=16):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="middle">{s}</text>')
label(420,34,'Identical pair counts, different longest empty runs',23)
for i,group in enumerate([A,B]):
    x0=218+404*i
    g=gaps(group,32)
    a=group[g.index(max(g))]
    svg.append(f'<circle cx="{x0}" cy="190" r="115" stroke="#cbd5df" stroke-width="2" fill="none"/>')
    for j in range(32):
        x=x0+115*sin(2*pi*j/32)
        y=190-115*cos(2*pi*j/32)
        if j in group:
            color='#08706a'
        elif (j-a)%32<max(g):
            color='#c25426'
        else:
            color='#ced6df'
        svg.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{color}"/>')
    label(x0,185,str(max(g)-1),34)
    label(x0,212,'empty sites')
label(420,342,'Teal sites are occupied. Orange marks one longest empty run.',15)
for t,c in enumerate(direct(A,32)):
    x=60+t*23
    svg.append(f'<rect x="{x}" y="{434-4*c}" width="17" height="{4*c}" fill="#30577a"/>')
    if t%4==0 or t==31:
        label(x+8,453,str(t),12)
label(420,474,'Shared directed pair counts by cyclic lag',14)
Path('figure.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
