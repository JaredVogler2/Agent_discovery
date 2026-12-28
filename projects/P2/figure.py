"""Draw certified intervals and the separate transformed-bound grid."""
import csv
from collections import defaultdict
ink, blue, red = '#1b3146','#00665f','#b1411d'
print('<svg xmlns="http://www.w3.org/2000/svg" width="852" height="534" viewBox="0 0 852 534">')
print('<rect width="852" height="534" fill="white"/><g font-family="DejaVu Sans,sans-serif">')


def label(x,y,t,size=15,color=ink,anchor='start'):
    print(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{t}</text>')


def line(x,y,u,v,color='#dbe1e6',width=1):
    print(f'<path d="M{x:.3f} {y} L{u:.3f} {v}" stroke="{color}" stroke-width="{width}"/>')


def dot(x,y):
    print(f'<circle cx="{x:.3f}" cy="{y}" r="3.6" fill="{red}"/>')


label(24,35,'Where the wavelength models reverse the mineral ranking',22)
label(24,63,'Shared shifts favor diopside while independent shifts favor actinolite.')
line(25,95,60,95,blue,8)
label(69,100,'Fixed bounds, verified interval',15,blue)
dot(387,95)
label(400,100,'Transformed bounds, reversing grid points',15,red)
with open('spans.csv') as f:
    spans = defaultdict(list)
    for r in csv.DictReader(f):
        spans[r['contaminant']].append(r)
with open('bounds.csv') as f:
    points = list(csv.DictReader(f))
X = lambda a: 161+1600*a
for v in range(0,41,5):
    x=X(v/100)
    line(x,127,x,465)
    label(x,488,str(v),14,anchor='middle')
for j,(k,rows) in enumerate(spans.items()):
    y=149+j*42
    label(24,y+4,k)
    line(161,y,801,y,'#e8edf1')
    for r in rows:
        if r['reversing']=='yes':
            line(X(float(r['left'])),y-5,X(float(r['right']))+.1,y-5,blue,8)
    for r in points:
        if r['contaminant']==k and r['new']=='1':
            dot(X(float(r['alpha'])),y+6)
    if j in [2,5]:
        line(24,y+20,808,y+20,'#bfcbd6')
label(481,518,'Added component (% of synthetic blend)',15,anchor='middle')
print('</g></svg>')
