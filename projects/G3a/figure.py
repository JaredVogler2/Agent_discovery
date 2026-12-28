"""Aggregate exact origin-wise bounds and draw Figure 1 using the saved CSV."""
import csv
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ['Miami', 'Dallas FAA', 'Minneapolis–St Paul', 'Phoenix', 'Seattle–Tacoma', 'New York JFK']


def main():
    results = defaultdict(dict)
    with (HERE/'phases.csv').open() as f:
        for row in csv.DictReader(f):
            key = row['station'],int(row['stride'])
            p = int(row['origin'])
            assert p not in results[key]
            results[key][p] = Q(row['low']),Q(row['high'])
    stations = sorted({k[0] for k in results})
    assert len(stations) == len(NAMES)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="850" height="410" viewBox="0 0 850 410">',
           '<rect width="850" height="410" fill="white"/>',
           '<g font-family="sans-serif" font-size="15" fill="#142f41">',
           '<text x="24" y="29" font-size="20" font-weight="bold">How often do ten missing days leave the slope sign unresolved?</text>',
           '<text x="24" y="56">Calendar origins admitting both signs with annual wet-day counts held fixed</text>',
           '<circle cx="232" cy="83" r="6" fill="#ab4615"/><text x="247" y="88">Clustered</text>',
           '<circle cx="425" cy="83" r="6" fill="#007577"/><text x="440" y="88">Dispersed</text>']
    for tick in (0, 100, 200, 300, 365):
        x = 213 + 1.55*tick
        svg.append(f'<path d="M{x} 110V365" stroke="#ced8de"/>')
        svg.append(f'<text x="{x}" y="390" text-anchor="middle">{tick}</text>')
    with (HERE/'phase_summary.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow(['station','stride','origins','both_signs','mean_width'])
        for j,st in enumerate(stations):
            y = 130 + 43*j
            svg.append(f'<text x="24" y="{y+5}">{NAMES[j]}</text>')
            for stride,color,align,dx in ((1,'#ab4615','end',-12),(36,'#007577','start',12)):
                values = results[st,stride]
                assert set(values)==set(range(365))
                for n in ([356,365] if stride==1 else [365]):
                    count = sum(values[i][0]<0<values[i][1] for i in range(n))
                    width = sum(values[i][1]-values[i][0] for i in range(n))/n
                    out.writerow([st,stride,n,count,width])
                x = 213+1.55*count
                if stride==1:
                    start = x
                else:
                    svg.append(f'<path d="M{start+7} {y}H{x-7}" stroke="#9aaeb9" stroke-width="2"/>')
                svg.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{color}"/>')
                svg.append(f'<text x="{x+dx}" y="{y+5}" text-anchor="{align}" fill="{color}">{count}</text>')
    svg.append('</g></svg>')
    (HERE/'origins.svg').write_text('\n'.join(svg)+'\n')


if __name__ == '__main__':
    main()
