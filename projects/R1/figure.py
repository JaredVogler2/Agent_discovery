"""Write an SVG from the sensitivity and precision results."""
import csv
from pathlib import Path

rows=[r for r in csv.DictReader(open('results.csv')) if r['state']=='PA']
d={r['mode']:float(r['D'])*100 for r in rows}
parts=[line.split() for line in Path('precision.txt').read_text().splitlines() if line.startswith('PA ') and line[3].isdigit()]
phase={(p[1],p[2]):float(p[4])*100 for p in parts}
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 368" width="850" height="368">')
print('<rect width="100%" height="100%" fill="#fafaf7"/><g font-family="sans-serif" fill="#152d3d">')
def text(x,y,s,size=15):
    print(f'<text x="{x}" y="{y}" font-size="{size}">{s}</text>')
text(24,32,'Pennsylvania  |  Minimum separation between onset distributions',21)
text(24,59,'Percentage points of probability mass, same two cohorts throughout',15)
for i,(label,x) in enumerate([('Recorded months',d['primary']),('Keep alternate releases',d['alternate']),
               ('Keep alternate visits + final',d['visits']),('Positive phase radius ≤ 0.5',phase['1','0']),
               ('Phase radius above 0.5 to < 1'.replace('<','&lt;'),phase['49','49'])]):
    y=87+i*46
    color='#146875' if i<3 else '#b54724'
    text(24,y+18,label)
    print(f'<rect x="263" y="{y}" width="{x*118}" height="23" fill="{color}"/>')
    text(273+x*118,y+17,f'{x:.3f}')
text(24,338,'Orange rows allow within-month timing variation, measured by combined phase radius in months.',14)
print('</g></svg>')
