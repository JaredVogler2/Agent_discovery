"""Direct diagram of threshold mode and reduced eigenvalue convergence."""
import csv,math
from pathlib import Path
from itertools import product

ink='#173243'
blue='#0c6b86'
accent='#ae3c19'
muted='#46616d'
dim='#cddde2'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="964" height="489" viewBox="0 0 964 489">',
     '<title>Critical mode at one vacancy and inverse instability threshold for chains</title>',
     '<rect width="964" height="489" fill="white"/>']

def label(x,y,s,size=14,color=ink,anchor='start',weight=400):
    out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{weight}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{s}</text>')
def line(a,b,c,d,color=dim,w=1,dash='none'):
    out.append(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="{color}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(a,b,c=blue,r=5):
    out.append(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{c}"/>')

label(24,34,'Vacancy stability depends on the arrangement of missing atoms',23,weight=700)
label(26,76,'A   One vacancy at the threshold',17,weight=700)
label(492,76,'B   Vacancy chains with three bond steps',17,weight=700)
label(26,101,'Only the six nearest atoms move.',14,muted)
label(492,101,'Inverse critical parameter  1 / γ',14,muted)

r=71
cx,cy=200,270
points={(i,j):(cx+r*(i+j/2),cy-r*j*math.sqrt(3)/2) for i,j in product(range(-2,3),repeat=2)
        if 0<max(abs(i),abs(j),abs(i+j))<=2}
for (i,j),p in points.items():
    for a,b in [(1,0),(0,1),(-1,1)]:
        if (i+a,j+b) in points:line(*p,*points[i+a,j+b],dim,2.2)
for (i,j),p in points.items():
    if i*i+j*j+i*j>1:dot(*p,muted,5)
out.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="none" stroke="{accent}" stroke-dasharray="4 3" stroke-width="2"/>')
for i in range(6):
    a=math.pi*i/3
    x,y=cx+r*math.cos(a),cy-r*math.sin(a)
    dot(x,y,blue,7)
    u,v=(-1)**i*math.sin(a),(-1)**i*math.cos(a)
    line(x,y,x+24*u,y+24*v,accent,3.3)
    triangle=[(x+32*u,y+32*v),(x+21*u-6*v,y+21*v+6*u),(x+21*u+6*v,y+21*v-6*u)]
    poly=' '.join(f'{a},{b}' for a,b in triangle)
    out.append(f'<polygon points="{poly}" fill="{accent}"/>')

X=lambda k:520+405*math.log2(k)/6
Y=lambda w:399-195*(w-18)
for y in [18,18.5,19]:
    line(X(1),Y(y),X(64),Y(y))
    label(508,Y(y)+5,str(y),13,muted,'end')
for k in [1,2,4,8,16,32,64]:
    line(X(k),135,X(k),Y(18))
    label(X(k),421,str(k),13,muted,'middle')
limit=15+3*math.sqrt(2)
line(X(1),Y(limit),X(64),Y(limit),muted,1,'3 3')
label(920,140,'Limit  15 + 3√2',14,muted,'end')
line(X(1),Y(19),X(64),Y(19),accent,2,'6 4')
line(X(1),Y(18),X(64),Y(18),muted,3)
label(920,389,'Axial (3,0)',14,muted,'end',700)
label(920,193,'Oblique (2,1)',14,blue,'end',700)
label(920,226,'Test at γ = 1/19',14,accent,'end')
prev=None
for row in csv.DictReader(open('chain.csv')):
    k=int(row['vacancies'])
    if k>64:break
    p=X(k),Y(float(row['largest']))
    if prev:line(*prev,*p,blue,2)
    dot(*p,blue,4 if k<9 else 2)
    prev=p
line(X(3),201,X(3)+24,252,accent,1.5)
label(X(3)+30,258,'First unstable length is 3',14,accent)
label(201,456,'Alternating tangential displacement',14,ink,'middle',700)
label(721,456,'Vacancies in open chain (log scale)',14,ink,'middle',700)
Path('figure.svg').write_text('\n'.join(out+['</svg>'])+'\n')
