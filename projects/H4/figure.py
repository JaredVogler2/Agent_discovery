"""Registered k=2 null and simulated contrasts."""
import csv
from pathlib import Path

with open('population.csv') as f:
    null=[r for r in csv.DictReader(f) if r['phase']=='uniform' and r['k']=='2' and float(r['H'])==.5]
with open('simulation.csv') as f:
    sim=list(csv.DictReader(f))

svg=['<svg xmlns="http://www.w3.org/2000/svg" width="880" height="348" viewBox="0 0 880 348">',
     '<rect width="880" height="348" fill="white"/>',
     '<g font-family="DejaVu Sans, sans-serif" fill="#1e3445">']
def text(x,y,s,fs=14,anchor="start"):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{fs}">{s}</text>')
def line(x,y,u,v,color="#dce3e8",width=1):
    svg.append(f'<path d="M {x} {y} L {u} {v}" stroke="{color}" stroke-width="{width}"/>')
def dot(x,y,c):
    svg.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')

teal="#126965"
rust="#a44525"
text(24,29,"Apparent diffusivity ratio",19)
text(24,52,"Short lag divided by long lag under H = 0.5")
for i in range(5):
    y=252-40*i
    line(62,y,391,y)
    text(54,y+5,f"{1+i/4:g}",13,"end")
for i,row in enumerate(null):
    x=96+i*86
    y=252-160*(float(row['apparent_short'])/float(row['apparent_long'])-1)
    line(x,252,x,y,teal,4)
    dot(x,y,teal)
    text(x,276,f"{float(row['sigma']):g}",13,"middle")
text(225,302,"Short-lag SD (pixels)",14,"middle")
text(463,29,"Paired zero-displacement contrast F",19)
text(463,52,"Simulation with simultaneous 99% intervals")
for val in (-.1,0,.1):
    y=168-640*val
    line(511,y,852,y,"#8396a5" if not val else "#dce3e8")
    text(504,y+5,f"{val:g}",13,"end")
for i,row in enumerate(sim):
    x=567+(i%3)*113+(-10 if i<3 else 10)
    color=teal if i<3 else rust
    hi=168-640*float(row['upper'])
    lo=168-640*float(row['lower'])
    line(x,lo,x,hi,color,2)
    for y in (hi,lo):
        line(x-5,y,x+5,y,color,1.5)
    dot(x,168-640*float(row['F_hat']),color)
    if i<3:text(x+10,276,row['H'],13,"middle")
text(680,302,"Hurst exponent H",14,"middle")
for x,color,label in [(548,teal,'SD 0.25'),(698,rust,'SD 1')]:
    dot(x,325,color)
    text(x+11,330,label,13)
svg.append('</g></svg>')
Path('figure.svg').write_text('\n'.join(svg)+'\n')
