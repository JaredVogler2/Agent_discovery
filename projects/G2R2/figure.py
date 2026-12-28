"""Plot the T=1, N=64 intervals within the registered search range."""
import csv
from math import log2
from pathlib import Path
ROOT = Path(__file__).resolve().parent
with (ROOT/'intervals.csv').open() as f:
    panel = {(float(r['tau']),r['mode']):r for r in csv.DictReader(f)
             if r['T']=='1' and r['N']=='64'}


def x(t):
    return 140+67*(log2(t)+6)


s = ['<svg xmlns="http://www.w3.org/2000/svg" width="805" height="405" viewBox="0 0 805 405">',
     '<rect width="805" height="405" fill="white"/>',
     '<g font-family="sans-serif" font-size="15" fill="#173750">',
     '<text x="18" y="28" font-size="20" font-weight="bold">Lag intervals from 65 readings along one descending ramp</text>',
     '<text x="18" y="56">True lag</text><text x="140" y="56" fill="#067367">Exact readings</text>',
     '<text x="310" y="56" fill="#ac4c15">Bounded error</text>',
     '<text x="493" y="56">Black dot = simulated lag</text>']
for j in range(-6,4):
    loc=x(2**j)
    lab = str(2**j) if j>=0 else f'1/{2**(-j)}'
    s.append(f'<path d="M{loc} 73V349" stroke="#dde5ed"/>')
    s.append(f'<text x="{loc}" y="370" text-anchor="middle">{lab}</text>')
for j in range(-4,2):
    tau = 2**j
    y = 93+46*(j+4)
    s.append(f'<text x="39" y="{y+5}" text-anchor="middle">{tau}</text>')
    for mode,color,dy in [('exact','#067367',-6),('bounded','#ac4c15',6)]:
        r=panel[tau,mode]
        left,right = x(float(r['lower'])),x(float(r['upper']))
        s.append(f'<path d="M{left} {y+dy}H{right}" stroke="{color}" stroke-width="6"/>')
    s.append(f'<circle cx="{x(tau)}" cy="{y}" r="3.4" fill="#17212c"/>')
s.append('<text x="447" y="397" text-anchor="middle">Time constant on a logarithmic scale, half-period = 1</text></g></svg>')
(ROOT/'intervals.svg').write_text('\n'.join(s)+'\n')
