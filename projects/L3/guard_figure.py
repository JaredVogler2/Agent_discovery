"""Plot the two selected controls and guards from the archived mask table."""
from pathlib import Path
from datetime import date,timedelta
import csv

data=[r for r in csv.DictReader(open('guards.csv')) if r['guard']=='4' and r['shift_centi']=='0']
assert len(data)==2
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="916" height="526" viewBox="0 0 916 526">',
     '<title>Observed local threshold exceedance masks off eastern Australia</title>',
     '<g font-family="DejaVu Sans, sans-serif" fill="#132d3f">']
def rect(x,y,w,h,c):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/>')
def text(x,y,t,size=16,align='start',weight=400):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{weight}">{t}</text>')
hot='#d85328'
cool='#e3edf2'
rect(0,0,916,526,'white')
text(26,38,'Two five-day events off eastern Australia',26,weight=700)
text(26,68,'Three-cell control at 33.875° S  /  Days relative to event onset',16)
rect(650,54,17,17,hot)
text(672,68,'Hot',15)
rect(736,54,17,17,cool)
text(758,68,'Cool',15)
for j,r in enumerate(data):
    y=142+j*198
    d=date.fromisoformat(r['start'])
    text(27,y-37,str(d)+'  to  '+str(d+timedelta(4)),18,weight=700)
    for i in range(3):
        text(105,y+22+i*33,f'{153.375+.25*i:.3f}° E',14,'end')
    for t,m in enumerate(map(int,r['masks'].split())):
        x=120+t*59
        text(x+28,y-9,str(t-4),14,'middle')
        for i in range(3):
            rect(x,y+i*33,55,29,hot if m&(1<<i) else cool)
    svg.append(f'<rect x="354" y="{y-2}" width="295" height="99" fill="none" stroke="#132d3f" stroke-width="2.5"/>')
    text(501,y+119,'Original event',14,'middle')
    text(232,y+119,'Earlier days',14,'middle')
    text(770,y+119,'Later days',14,'middle')
text(26,502,'Both events fit a single pulse inside the box. Neither fits all thirteen days.',17)
svg.append('</g></svg>')
Path('guards.svg').write_text('\n'.join(svg)+'\n')
