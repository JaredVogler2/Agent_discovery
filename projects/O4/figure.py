"""Plot cohort effects and design RMS from archived tables."""
import csv
ink, teal, brick = '#1d3144', '#006955', '#a34124'
print('<svg xmlns="http://www.w3.org/2000/svg" width="840" height="510" viewBox="0 0 840 510">')
print('<rect width="840" height="510" fill="#fff"/><g font-family="DejaVu Sans,sans-serif">')


def text(x, y, t, size=15, align='start', color=ink):
    print(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{align}" font-size="{size}">{t}</text>')


def line(x, y, a, b, color='#dfe3e6', width=1):
    print(f'<path d="M{x} {y}L{a} {b}" fill="none" stroke="{color}" stroke-width="{width}"/>')


def dot(x, y, color):
    print(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')


text(25, 31, 'A    One tie rule creates a peak, the other a trough', 21)
text(25, 57, 'Expected covariance relative to the 11- and 13-series average')
text(591, 56, '≥ 75%', 16, color=teal)
text(693, 56, '&gt; 75%', 16, color=brick)
for i, (code, name) in enumerate([('az','Arizona'), ('nm','New Mexico'), ('co','Colorado'), ('ut','Utah')]):
    with open(code+'-summary.csv') as f:
        rows = list(csv.DictReader(f))
    x = 88+i*190
    text(x+65, 91, name, 16, 'middle')
    for val in (.75, 1, 1.25):
        y = 178-(val-1)*236
        if i == 0:
            text(66, y+5, f'{val:.2f}', 14, 'end')
        line(x-5, y, x+135, y, '#9aa8b4' if val==1 else '#dfe3e6')
    for j in range(3):
        text(x+65*j, 274, 11+j, 14, 'middle')
    for label, color, offset in [('primary',teal,-9), ('strict',brick,17)]:
        a, b, c = [float(r['centered']) for r in rows if r['test'] == label]
        y1, y2, y3 = [178-236*(2*v/(a+c)-1) for v in (a,b,c)]
        line(x,y1,x+65,y2,color,2)
        line(x+65,y2,x+130,y3,color,2)
        dot(x+65,y2,color)
        text(x+65, y2+offset, f'{2*b/(a+c):.2f}', 13, 'middle', color)
    dot(x, y1, ink)
    dot(x+130, y3, ink)
text(440, 296, 'Series per collection', 14, 'middle')
line(26, 315, 814, 315)
text(25, 347, 'B    How much change remains after averaging subsets?', 21)
text(25, 373, 'RMS difference from the original 11-series cohort, in covariance units × 1,000')
for i, row in enumerate(open('population.txt').read().splitlines()[1:]):
    name, resid, base, ratio = row.split()
    y = 410+56*i
    text(25, y+4, ['Colorado', 'Utah'][i], 16)
    for z, val, color, label in [(y-10, float(base),ink,'binary'), (y+11, float(resid),teal,'averaged')]:
        end = 136+295000*val
        line(136, z, end, z, color, 10)
        text(end+8, z+5, f'{val*1000:.3f}   {label}', 14, color=color)
print('</g></svg>')
