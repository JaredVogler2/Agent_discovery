"""Illustrate the largest matched-hour difference error in the exploratory panel."""
import csv
from pathlib import Path

here = Path(__file__).resolve().parent
with (here/'hourly_results.csv').open() as f:
    row = max((r for r in csv.DictReader(f) if r['eligible']=='1' and r['design']=='primary'),
              key=lambda r:int(r['max_error_tenths']))
assert (row['A'],row['B'],row['year'])==('8518750','8531680','2024')
reference = int(row['diff_tenths'])/10
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="410" viewBox="0 0 760 410">',
       '<rect width="760" height="410" fill="white"/>',
       '<g font-family="sans-serif" font-size="15" fill="#152f47">',
       '<text x="24" y="29" font-size="19" font-weight="bold">The Battery minus Sandy Hook, matched hours in 2024</text>',
       '<text x="24" y="56">Difference in time at or above each local NOS minor threshold (hours)</text>']
for tick in range(-8,7,2):
    y = 192-18*tick
    svg.append(f'<path d="M67 {y}H720" stroke="#b5c8cf"/>')
    svg.append(f'<text x="52" y="{y+5}" text-anchor="end">{tick}</text>')
for i,val in enumerate(map(int,row['diff_hours'].split())):
    x = 100+65*i
    y = 192-18*val
    color = '#ad4616' if val*reference<0 else '#0a7772'
    svg.append(f'<rect x="{x-19}" y="{min(y,192)}" width="38" height="{abs(val)*18}" fill="{color}"/>')
    svg.append(f'<text x="{x}" y="359" text-anchor="middle">{6*i:02}</text>')
y = 192-18*reference
svg.append(f'<path d="M67 {y}H720" stroke="#172e43" stroke-width="2" stroke-dasharray="6 3"/>')
svg.append('<path d="M67 192H720" stroke="#152f47" stroke-width="2"/>')
svg.append('<text x="380" y="388" text-anchor="middle">Minute past each UTC hour</text>')
svg.append('<text x="76" y="112">Dashed line = six-minute reference (−2.4 h)</text>')
svg.append('<text x="76" y="137" fill="#ad4616">Orange bars reverse the ranking</text></g></svg>')
(here/'origins.svg').write_text('\n'.join(svg)+'\n')
