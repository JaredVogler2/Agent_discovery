"""Draw the two sharp examples at d=6 and M=4."""
from pathlib import Path
import csv

with open('families.csv') as f:
    cases=[r for r in csv.DictReader(f) if r['d']=='6' and r['M']=='4']
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="830" height="388" viewBox="0 0 830 388">',
     '<rect width="830" height="388" fill="white"/>',
     '<g font-family="DejaVu Sans, sans-serif" fill="#17344d">']
def label(x,y,s,fs=14):
    svg.append(f'<text x="{x}" y="{y}" font-size="{fs}">{s}</text>')
def ln(x,y,a,b,c="#ced5d8",w=1):
    svg.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}"/>')
label(20,28,'Forced release patterns for cohorts of four',22)
label(20,51,'Each segment joins a cohort’s two possible first departures. Boarding counts force its earlier choice.')
for j,row in enumerate(cases):
    x=23+j*409
    label(x,87,['Disjoint pairs','Overlapping pairs'][j],18)
    pos=[x+80+54*i for i in range(6)]
    for i,p in enumerate(pos):
        label(p-5,113,str(i+1))
        ln(p,121,p,241)
    label(x,113,'Train')
    for g,i in enumerate(range(0,5,1 if j else 2)):
        y=135+23*g
        label(x,y+4,f'Gate {g+1}')
        ln(pos[i],y,pos[i+1],y,'#10746a',4)
        for p in pos[i:i+2]:
            svg.append(f'<circle cx="{p}" cy="{y}" r="5" fill="#10746a"/>')
    for m,(txt,arr) in enumerate([('Ready',[4,4,4,4,4,0] if j else [4,0]*3),
                                  ('Board',[1,4,4,4,4,3] if j else [1,3]*3),
                                  ('Waiting',[3]*5+[0] if j else [3,0]*3)]):
        y=266+21*m
        label(x,y,txt)
        for p,v in zip(pos,arr):
            label(p-5,y,str(v))
    label(x,346,f"Minimum misses    Free {row['shared_free']}    FIFO {row['shared_fifo']}",16)
label(20,375,'Individual readiness permits zero misses in both examples. Waiting is measured after departure.')
svg.append('</g></svg>')
Path('figure.svg').write_text('\n'.join(svg)+'\n')
