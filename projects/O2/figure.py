"""Build a vector figure with standard Python only."""
import csv
from sets import feasible
with open('summary.csv') as f:
    rows = {r['group']:r for r in csv.DictReader(f)}
with open('lengths.csv') as f:
    fine = [r for r in csv.DictReader(f) if r['year']=='2016' and r['setting']=='fine' and r['low']=='1']
support = feasible(tuple(range(0,451,25)),(1,)*19,1)
missing = sorted(set(range(min(support),max(support)+1))-support)
assert missing==list(range(250,451,25))
assert sum(int(r['Shull'])-int(r['Ssize']) for r in fine)==26*len(missing)
with open('figure.svg','w') as out:
    def write(x): print(x,file=out)
    def label(x,y,s,size=15,bold=400,anchor='start'):
        write(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{bold}">{s}</text>')
    write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 510" font-family="DejaVu Sans, sans-serif" fill="#152d40"><rect width="880" height="510" fill="#fafaf8"/>')
    label(25,35,'Transfer to 104 P18 stations with sampled low oxygen',23,700)
    label(25,65,'Mean width (dbar) and number of covered stations at each spacing')
    for i,(key,name) in enumerate([('K','All crossings'),('S','Target score'),('lin','Linear residual'),('zero','Zero budget')]):
        y=108+65*i
        label(25,y+9,name,17,600)
        for j,(s,c) in enumerate([('main1','#135575'),('fine1','#217e71')]):
            r = rows[s]
            v = float(r[key+'width'])
            yy = y+j*23
            write(f'<rect x="249" y="{yy-14}" width="{v*.82}" height="17" fill="{c}"/>')
            label(238,yy,['100','50'][j],14,400,'end')
            label(258+v*.82,yy,f"{v:.0f}  ·  {r[key+'hit']}/104",14)
    label(25,375,'Fine grid, all sampled cells low, at most one extra crossing pair',18,700)
    label(25,400,'Nine lengths in the interval are impossible. Each red tick marks one exclusion.')
    for value in range(226,452):
        x=40+3.5*(value-226)
        c = '#217e71' if value in support else '#bf352e'
        h = 16 if value in support else 38
        write(f'<rect x="{x}" y="{442-h/2}" width="3.5" height="{h}" fill="{c}"/>')
    for v in [226,*missing]:
        label(42+3.5*(v-226),482,str(v),14,400,'middle')
    label(440,503,'Longest run (2 dbar cells)',13,400,'middle')
    write('</svg>')
