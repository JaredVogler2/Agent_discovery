"""Render an interval plot with no plotting dependency."""
import csv
from pathlib import Path
from calendar import month_abbr

rows=[r for r in csv.DictReader(open('changes.csv')) if (r['unit'],r['second'],r['delta'])==('km2','2008','4')]
assert len(rows)==8
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="910" height="575" viewBox="0 0 910 575">',
     '<title>Feasible changes in marginal ice extent between 2007 and 2008</title>',
     '<rect width="100%" height="100%" fill="white"/>',
     '<g font-family="DejaVu Sans, sans-serif" fill="#152638">']
def line(x,y,u,v,col,w=1):
    svg.append(f'<path stroke="{col}" stroke-width="{w}" d="M{x:.3f} {y} H{u:.3f} V{v}"/>')
def txt(x,y,s,size=15,align='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{align}">{s}</text>')
def X(n):
    return 460+int(n)*0.00022
grey,teal='#9b9fb3','#00756d'
txt(25,32,'How much could marginal ice extent have changed?',23)
txt(25,58,'2008 minus 2007  /  Million km²  /  Common cutoffs at 15%, 76% and 84%',16)
for x,color,label in [(25,grey,'Global ice area'),(240,teal,'Area within 76–83%')]:
    line(x,86,x+35,86,color,7)
    txt(x+45,91,label)
svg.append('<circle cx="510" cy="86" r="5"/>')
txt(525,91,'Observed from full grid')
txt(880,91,'Local sign',14,'end')
for i in range(-3,4):
    x=X(i*500000)
    line(x,109,x,520,'#415060' if i==0 else '#e1e4ef',1.5)
    txt(x,548,f'{i/2:g}',14,'middle')
for i,r in enumerate(rows):
    y=134+i*47+(15 if i>=4 else 0)
    txt(25,y+6,r['hemisphere'].capitalize()+'  '+month_abbr[int(r['month'])])
    for name,col,offset in [('global_area',grey,-6),('local',teal,6)]:
        lo,hi=[int(r[f'{name}_{k}']) for k in ['lo','hi']]
        line(X(lo),y+offset,X(hi),y+offset,col,7)
    svg.append(f'<circle cx="{X(r["actual"]):.3f}" cy="{y+6}" r="5.3" stroke="white"/>')
    txt(880,y+6,'+' if lo>0 else '−' if hi<0 else '?',21,'end')
svg.append('</g></svg>')
Path('intervals.svg').write_text('\n'.join(svg)+'\n')
