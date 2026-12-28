"""Draw signed differences for every primary reversal in the two panels."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
names = {'12842':'Tampa', '14739':'Boston', '24127':'Salt Lake City', '24229':'Portland',
         '14733':'Buffalo','24131':'Boise'}
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="950" height="348" viewBox="0 0 950 348">',
       '<rect width="950" height="348" fill="white"/>',
       '<g fill="#19354c" font-size="15" font-family="sans-serif">',
       '<text x="20" y="31" font-size="21" font-weight="bold">When the two endpoint rankings agree but the middle years disagree</text>',
       '<text x="20" y="59">Longest qualifying spell, first station minus second, in days</text>',
       '<text x="20" y="93" font-weight="bold">Summer and stations</text>']
for i in range(11):
    svg.append(f'<text x="{303+i*58}" y="93" text-anchor="middle">{1981+i}</text>')
j = 0
for prefix in ('','replication_'):
    with (ROOT/(prefix+'pairs.csv')).open() as f:
        for r in csv.DictReader(f):
            if r['method']!='primary' or r['endpoint_test']!='hidden':
                continue
            diff = list(map(int,r['duration_diff'].split()))
            y = 107+44*j
            label = f"{r['target']}   {names[r['A'][-5:]]} − {names[r['B'][-5:]]}"
            svg.append(f'<text x="20" y="{y+24}">{label}</text>')
            for i,v in enumerate(diff):
                x = 303+i*58
                reverse = v*diff[0]<0
                fill = '#aa4417' if reverse else '#e0eef4' if v else '#edf0ec'
                ink = 'white' if reverse else '#19354c'
                text = f'{v:+d}'.replace('-','−') if v else '0'
                svg.append(f'<rect x="{x-27}" y="{y}" width="54" height="39" fill="{fill}"/>')
                svg.append(f'<text x="{x}" y="{y+25}" fill="{ink}" text-anchor="middle">{text}</text>')
            j+=1
assert j==4
svg.append('<text x="20" y="312">Columns show the first year of each 30-year baseline. Orange denotes a strict reversal of both endpoint rankings.</text>')
svg.append('</g></svg>')
(ROOT/'reversals.svg').write_text('\n'.join(svg)+'\n')
