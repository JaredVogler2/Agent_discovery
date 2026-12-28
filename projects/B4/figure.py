"""Draw sign changes and pair rankings. N=32."""
from models import ROOT,root,transfer
import csv
from itertools import product

svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1030 455">',
     '<rect width="1030" height="455" fill="white"/>',
     '<g font-family="sans-serif" fill="#173651">']
blue,orange='#006f74','#ae491b'
def text(x,y,s,size=15,weight=400,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')

def line(points,color='#d5dee6',width=1):
    path=' '.join(f'{x:.3f},{y:.3f}' for x,y in points)
    svg.append(f'<polyline points="{path}" stroke="{color}" stroke-width="{width}" fill="none"/>')

text(25,35,'Removing the segment mean can raise or lower the first Welch bin',24,650)
text(25,63,'Periodic Hann, 32 samples per segment, no padding. Power at the first bin is compared with its own raw value in A.',15)
text(25,108,'A    Relative change for a single tone',18,620)
text(566,108,'B    Ratio of bin 1 to bin 4 power',18,620)
for y,value in zip(range(150,391,60),['1','0.5','0','−0.5','−1']):
    line([(63,y),(507,y)],'#8094a8' if value=='0' else '#d5dee6')
    text(55,y+5,value,13,400,'end')
for k in range(7):
    text(63+74*k,411,k,13,400,'middle')
for j in range(6):
    points=[]
    for i in range(1,501):
        u=j+i/501
        p,q=transfer(32,u)
        points.append((63+74*u,270-120*(q-p)/(q+p)))
    line(points,blue,2.5)
for j in range(3,7):
    for u in (j-.00001,j+.00001):
        p,q=transfer(32,u)
        svg.append(f'<circle cx="{63+74*j}" cy="{270-120*(q-p)/(q+p)}" r="3" fill="white" stroke="{blue}"/>')
text(286,438,'Tone frequency in cycles per segment',14,500,'middle')
text(66,133,'(Demeaned − raw) / (demeaned + raw)',14)
data={}
with (ROOT/'spectra.csv').open() as fp:
    for r in csv.DictReader(fp):
        if int(r['N'])==32:
            data[r['label'],int(r['bin'])]=r
for j in range(6):
    x=650+j*64
    line([(x,157),(x,390)],'#8094a8' if j==2 else '#d5dee6',2 if j==2 else 1)
    text(x,411,j/2,13,400,'middle')
for i,(key,color) in enumerate((('raw',blue),('adjusted',orange))):
    x=670+i*130
    line([(x,133),(x+24,133)],color,10)
    text(x+32,138,'Raw' if not i else 'Demeaned',14)
    for j,name in enumerate(('A','B','C','control')):
        y=174+58*j+19*i
        v=float(data[name,1][key])/float(data[name,4][key])
        line([(650,y),(650+128*v,y)],color,14)
        text(657+128*v,y+5,f'{v:.2f}',12)
        if i==0:
            text(640,y+14,name,14,550,'end')
text(812,438,'Ratio above 1 favors bin 1',14,500,'middle')
(ROOT/'rank.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
