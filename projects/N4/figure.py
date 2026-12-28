"""Render a standalone vector chart without plotting dependencies."""
import csv
from datetime import date

ink, teal, coral = '#203247', '#00685e', '#ac4222'
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 545" width="850" height="545">')
print('<rect width="850" height="545" fill="#fff"/>')
print('<g font-family="DejaVu Sans, sans-serif">')


def label(x, y, text, size=15, color=ink, align='start'):
    print(f'<text fill="{color}" font-size="{size}" x="{x}" y="{y}" text-anchor="{align}">{text}</text>')


def line(x1, y1, x2, y2, color='#dee2e6', w=1):
    print(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="{w}"/>')


def dot(x, y, color, r=5):
    print(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')


label(24, 32, 'A    Mean squared change relative to weekday-balanced sampling', 21)
x = lambda r: 202 + 510*(r-.75)
for z in (.8, 1., 1.2, 1.4, 1.6, 1.8):
    line(x(z), 69, x(z), 260, ink if z == 1 else '#dee2e6')
    label(x(z), 61, f'{z:.1f}', align='middle')
for split, name, start, color in [('development', '2021–23', 86, teal), ('holdout', '2024', 192, coral)]:
    with open(split+'-summary.csv') as f:
        ratios = {r['test']: float(r['ratio']) for r in csv.DictReader(f)}
    for j, (key, desc) in enumerate([('primary','EPA'), ('cap','capped'), ('episode','omit episode')]):
        y = start+29*j
        label(24, y+5, name if not j else '', color=color)
        label(100, y+5, desc, 14)
        value = ratios[key]
        line(x(1), y, x(value), y, color, 3)
        dot(x(value), y, color)
        label(x(value)+13, y+5, f'{value:.3f}', color=color)
line(24, 279, 826, 279)
label(24, 313, 'B    High weekend values added by the three-day schedule', 21)
label(24, 340, 'Sheridan County, 2024   •   PM₂.₅ in µg/m³', 15)
for k, (color, name) in enumerate([(ink, 'both'), (coral, 'added'), ('#9eaab9', 'neither')]):
    dot(526+102*k, 335, color)
    label(538+102*k, 340, name)
with open('county.csv') as f:
    rows = list(csv.DictReader(f))
for month, origin, n, name in [(7, 75, 11, 'July'), (10, 440, 17, 'October')]:
    start = 9 if month == 7 else 3
    xx = lambda i: origin+320*i/(n-1)
    for z in (0, 60, 120):
        line(origin, 486-z, origin+320, 486-z)
        label(origin-9, 491-z, z, 13, align='end')
    for i in range(n):
        day = date(2024, month, start+i)
        t = day.timetuple().tm_yday-1
        if i % 2 == 0:
            label(xx(i), 506, day.day, 13, align='middle')
        for record in rows:
            if record['duration'] == '1 HOUR' and record['date'] == day.isoformat():
                pos = xx(i)+(-4 if record['site'].endswith('2') else 4)
                dot(pos, 486-float(record['mean']), {0: ink, 3: coral}.get(t % 6, '#9eaab9'), 3.8)
    label(origin+160, 531, name, align='middle')
print('</g></svg>')
