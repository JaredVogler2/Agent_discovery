"""Generate the two-panel A3 sensitivity figure from exact tables."""
from math import sqrt
from bounds import C,R,ROOT,F,csv

def read(name):
    with (ROOT/name).open() as fp:
        return list(csv.DictReader(fp))

svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 414">',
     '<rect width="980" height="414" fill="white"/>',
     '<g font-family="sans-serif" fill="#15304e">']

def text(x,y,s,size=14,bold=400,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{bold}" text-anchor="{anchor}">{s}</text>')

def line(points,color='#c6d1dc',width=1):
    coords=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
    svg.append(f'<polyline points="{coords}" stroke="{color}" stroke-width="{width}" fill="none"/>')

text(24,35,'How percentage rounding limits reversals from changes in precision',24,680)
text(26,80,'A    Maximum arm variance ratio',18,640)
text(520,80,'B    Fraction of the reversal bound reached',18,640)
for start,vals in [(76,['1.00','1.02','1.04','1.06','1.08']),(560,['0','25%','50%','75%','100%'])]:
    for j,val in enumerate(vals):
        line([(start,325-50*j),(start+360,325-50*j)])
        text(start-8,330-50*j,val,13,400,'end')
for j in range(9):
    text(76+45*j,347,10*(j+1),13,400,'middle')
for j in range(7):
    text(560+60*j,347,j+3,13,400,'middle')
text(250,378,'Reported arm percentage',15,550,'middle')
text(737,378,'Exponent m in N = 10ᵐ',15,550,'middle')
points=[(76+(int(r['percent'])-10)*4.5,325-2500*float(F(r['ratio_sup'])-1))
        for r in read('cells.csv') if r['rule']=='exclude' and r['ratio_sup']]
line(points,'#056e70',3)
text(251,149,'Peak at 11% and 89%',14,550,'middle')
for flag,color,label,y in [('0','#ab4c18','One-count differences',245),
                           ('1','#056e70','Equal absolute effects',182)]:
    points=[]
    for j in range(3,10):
        z=max(F(r['T2W_over_Q']) for r in read('bound.csv')
              if r['equal_magnitude']==flag and int(r['m'])==j)
        points.append((560+60*(j-3),325-200*sqrt(z/C**2)))
    line(points,color,3)
    for x,t in points:
        svg.append(f'<circle cx="{x}" cy="{t:.2f}" r="4" fill="{color}"/>')
    line([(675,y-5),(696,y-5)],color,3)
    text(705,y,label,14)
(ROOT/'bounds.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
