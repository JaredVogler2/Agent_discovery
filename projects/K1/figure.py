"""Site-level error contrasts under the primary registered specification."""
import csv
from pathlib import Path

data={}
with open('station.csv') as f:
    for row in csv.DictReader(f):
        if (row['depth'],row['floor'],row['label'])==('5-10','0.05','wet'):
            data.setdefault(row['site'],{})[row['method']]=row
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="430" viewBox="0 0 920 430">',
     '<rect width="920" height="430" fill="white"/>',
     '<g font-family="DejaVu Sans, sans-serif" fill="#1e3445">']
def text(x,y,s,fs=14,anchor="start"):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}">{s}</text>')
def line(x,y,u,v,color="#dce3e8",width=1):
    svg.append(f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-width="{width}"/>')
def dot(x,y,c):
    svg.append(f'<circle cx="{x}" cy="{y}" r="4.4" fill="{c}"/>')
teal="#126965"
rust="#b84d1c"
text(21,31,"Clock-shift errors at 5–10 cm during wet weeks",21)
text(21,56,"Mean absolute error in minutes, 2023–24. Each row represents one station.")
text(21,95,"Station (weeks)",15)
for start,maximum,step,title in ((252,120,30,"Relative to the injected shift"),(606,15,3,"After subtracting the unshifted estimate")):
    text(start,95,title,15)
    for m in range(0,maximum+1,step):
        p=start+275*m/maximum
        line(p,109,p,351)
        text(p,370,str(m),13,'middle')
for j,(site,rows) in enumerate(data.items()):
    y=122+j*31
    name=site.split('_')
    text(21,y+5,f"{name[0]} · {' '.join(name[1:-2])} ({rows['joint']['weeks']})")
    for label,start,maximum in (('MAE',252,120),('paired_MAE',606,15)):
        x,u=[start+275*float(rows[method][label])*60/maximum for method in ['joint','phase']]
        line(x,y-3,u,y+3,'#8396a5',1.5)
        dot(x,y-3,teal)
        dot(u,y+3,rust)
for x,color,label in [(250,teal,'Joint diffusion and shift'),(535,rust,'Phase only')]:
    dot(x,401,color)
    text(x+13,406,label)
svg.append('</g></svg>')
Path('figure.svg').write_text('\n'.join(svg)+'\n')
