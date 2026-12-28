"""Illustrate the two synthetic trajectories using the registered grid witness."""
import csv,math
from fractions import Fraction
with open('witness.csv') as f:
    rows=list(csv.DictReader(f))
with open('observed.csv') as f:
    emp=[r for r in csv.DictReader(f) if r['mode']=='rounded' and r['coarse']=='h6' and r['p']=='10' and r['omit']=='0']
ink='#193249'
o='#b84f20'
t='#006f6a'
gray='#c2cdd1'
with open('figure.svg','w') as out:
    def emit(s):print(s,file=out)
    def line(x,y,xx,yy,color=gray,width=1):
        emit(f'<path d="M{x} {y} L{xx} {yy}" stroke="{color}" stroke-width="{width}"/>')
    def label(x,y,s,size=15,w=400,anchor='start',color=ink):
        emit(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{color}">{s}</text>')
    emit('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 510" font-family="DejaVu Sans,sans-serif" fill="#fafaf8"><rect width="1040" height="510"/>')
    label(30,38,'What six-hour checks miss',25,700)
    label(30,77,'A   Synthetic head during the lowest-inflow path',17,700)
    label(630,77,'B   Separate historical check',17,700)
    def X(v):return 85+120*v
    def Y(h):return 395-390*(h-.70)
    for h in (.7,.8,.9,1.,1.1,1.2,1.3,1.4):
        line(X(0),Y(h),X(4),Y(h),ink if h==1 else gray,1.4 if h==1 else .7)
        label(71,Y(h)+4,h,14,400,'end')
    for j in range(5):
        line(X(j),Y(.7),X(j),Y(1.4))
        label(X(j),418,str(j*6),15,400,'middle')
    for mode,col in (('ends',o),('full',t)):
        for j in range(4):
            selected=[r for r in rows if int(r['block'])==j and r['mode']==mode]
            points=sorted((float(Fraction(r['time'])),float(Fraction(r['storage'])),float(Fraction(r['q']))) for r in selected)
            for (x,v,q),(xx,vv,_) in zip(points,points[1:]):
                ds=[]
                for s in range(51):
                    z=s/50
                    ds.append(f'{X(x+z*(xx-x)):.3f},{Y(math.sqrt(v+z*(vv-v))-.1*q*q):.3f}')
                emit(f'<polyline points="{" ".join(ds)}" fill="none" stroke="{col}" stroke-width="3"/>')
            for x,v,q in points:
                emit(f'<circle cx="{X(x)}" cy="{Y(math.sqrt(v)-.1*q*q)}" fill="{col}" r="4"/>')
    label(495,395,'21 h',14,700,'middle',o)
    label(318,451,'Time (hours)',16,400,'middle')
    label(45,483,'Endpoint schedule',16,700,'start',o)
    label(230,483,'Continuous check',16,700,'start',t)
    label(432,483,'Floor = 1',16,700)
    label(630,115,'Days with an hourly dip among days passing',15)
    label(630,139,'all five coarse checks at the 2023 benchmark',15)
    for j,y in enumerate(('2024','2025')):
        top=200+120*j
        a,b=[r for r in emp if r['year']==y]
        label(630,top-16,f'{y}    {a["hidden"]} of {a["eligible"]} days',17,700)
        for row,col,dy in [(a,o,0),(b,t,30)]:
            length=float(row['rate'])*20500
            emit(f'<rect x="630" y="{top+dy}" width="{length}" height="21" fill="{col}"/>')
            label(639+length,top+dy+17,f'{100*float(row["rate"]):.2f}%',14)
    label(630,421,'Any dip',15,700,'start',o)
    label(745,421,'Dip of at least 0.10 m',15,700,'start',t)
    label(630,452,'USACE elevation differences rounded to 1 µm',14)
    label(630,478,'This benchmark is descriptive only.',14)
    emit('</svg>')
