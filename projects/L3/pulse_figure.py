"""Render discrete-time pulse and mask witnesses. No plotting packages."""
from pathlib import Path
from fractional import generate
from fractions import Fraction as F

svg=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="650" viewBox="0 0 960 650">',
     '<title>Persistent mean heating from four-day pulses and ambiguous delay inference</title>',
     '<g font-family="DejaVu Sans, sans-serif" fill="#132d3f">']
def rect(x,y,w,h,c):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/>')
def text(x,y,t,size=16,align='start',weight=400):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{weight}">{t}</text>')
def matrix(x,y,seq,n,dx,dy):
    for t,m in enumerate(seq):
        text(x+t*dx+dx//2,y-9,str(t),13,'middle')
        for i in range(n):
            rect(x+t*dx,y+i*dy,dx-3,dy-3,hot if m&(1<<i) else cool)
    for i in range(n):
        text(x-12,y+(i+0.64)*dy,'Cell '+str(i),14,'end')

hot='#d85328'
cool='#e3edf2'
rect(0,0,960,650,'white')
text(30,38,'Ten days above threshold, four days per cell',26,weight=700)
text(30,68,'Cells warm in sequence. The mean passes when at least two cells are hot.',17)
rect(765,53,17,17,hot)
text(790,67,'Hot',15)
rect(835,53,17,17,cool)
text(860,67,'Cool',15)
masks=generate(6,14,0,4,2)
text(88,103,'Day',14,'end')
matrix(110,112,masks,6,58,31)
for t,m in enumerate(masks):
    rect(110+t*58,308,55,26,'#15776f' if m.bit_count()>=2 else '#d4d5d9')
text(98,327,'Mean',15,'end')
text(110,362,'The same pulses started together exceed the threshold for four days.',15)
text(30,414,'Ordered arrivals alone cannot establish constant speed',23,weight=700)
m=generate(3,5,-1,2,F(5,2))
assert m==(1,1,2,2,6)
for x,seq,title,subtitle in [(110,m,'Fractional delay fits','2 < delay < 3 days per cell'),
                             (575,(1,1,1,2,4),'No constant delay fits','A common duration is impossible')]:
    text(x,453,title,18,weight=700)
    matrix(x,496,seq,3,65,32)
    text(x,619,subtitle.replace('<','&lt;'),16)
svg.append('</g></svg>')
Path('pulse.svg').write_text('\n'.join(svg)+'\n')
