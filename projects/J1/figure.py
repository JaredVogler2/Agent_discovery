"""Discrete support plot from complete eligible paired costs."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
with (ROOT/'costs.csv').open() as f:
    rows = [r for r in csv.DictReader(f) if r['subset']=='all']
names = sorted({r['sequence'] for r in rows})
s = ['<svg xmlns="http://www.w3.org/2000/svg" width="920" height="374" viewBox="0 0 920 374">',
     '<rect width="920" height="374" fill="white"/>',
     '<g fill="#173650" font-family="sans-serif" font-size="15">',
     '<text x="22" y="32" font-size="20" font-weight="bold">Which early-minus-late MAXC differences are possible?</text>',
     '<circle cx="32" cy="60" r="7" fill="#aa4819"/><text x="48" y="65">All boundary events rounded up</text>',
     '<circle cx="367" cy="60" r="6" fill="#066b6b"/><text x="383" y="65">Other attainable differences</text>']
for i in range(-8,11):
    x = 155+40*(i+8)
    color = '#496983' if i==0 else '#d6e3ea'
    s.append(f'<path d="M{x} 84V303" stroke="{color}"/>')
    tick = f'{i/10:.1f}'.replace('-','−')
    s.append(f'<text x="{x}" y="327" font-size="13" text-anchor="middle">{tick}</text>')
for j,name in enumerate(names):
    y = 105+44*j
    s.append(f'<text x="22" y="{y+5}">{name}</text>')
    for row in rows:
        if row['sequence']==name:
            x = 155+40*(int(row['difference'])+8)
            color,r = ('#aa4819',9) if row['cost']=='0' else ('#066b6b',6)
            s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')
s.append('<text x="515" y="358" text-anchor="middle">First week minus second week, magnitude units</text></g></svg>')
(ROOT/'support.svg').write_text('\n'.join(s)+'\n')
