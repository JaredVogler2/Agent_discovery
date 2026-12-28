"""Illustrate exact peak withdrawals on a matched pair, in model units."""
from inputs import ROOT,profiles
from itertools import accumulate

A,B=profiles(2,1,1)
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 560">',
     '<rect width="1000" height="560" fill="#fff"/>',
     '<g fill="#18324b" font-family="sans-serif">']

def text(x,y,t,size=15,bold=400,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{bold}" text-anchor="{anchor}">{t}</text>')

def path(points,color='#d9e1e5',width=1):
    v=' '.join(f'{x:.1f},{y:.1f}' for x,y in points)
    svg.append(f'<polyline points="{v}" stroke="{color}" stroke-width="{width}" fill="none"/>')

text(38,39,'Switching two equal-energy pulses changes the reserve requirement',24,650)
text(38,68,'Response and release each take two steps. A one-tick plateau adds one unit of discharge power.',16)
for index,(p,title,c,peak) in enumerate(((A,'Rapid pulse first','#aa4926',44),(B,'Smooth pulse first','#087975',42))):
    x=65+index*488
    text(x,114,title,19,600)
    text(x,139,'Required initial energy  '+str(peak),16,550)
    X=lambda t:x+3.55*t
    for h in (-1,0,1,2,3,4,5):
        y=262-20*h
        path([(x,y),(X(len(p)-1),y)])
        text(x-12,y+4,str(h),12,400,'end')
    path([(X(i),262-20*v) for i,v in enumerate(p)],c,2)
    text(x,305,'Baseline power',14,500)
    S=list(accumulate(p))
    for v in (0,10,20,30,40):
        y=483-3.4*v
        path([(x,y),(X(len(p)-1),y)])
        text(x-12,y+4,str(v),12,400,'end')
    path([(X(i),483-3.4*v) for i,v in enumerate(S)],c,2)
    path([(x,483-3.4*peak),(X(len(p)-1),483-3.4*peak)],'#223456',1.6)
    for t in (0,20,40,60,80,100,115):
        text(X(t),503,str(t),12,400,'middle')
    text(x,532,'Cumulative withdrawal by tick and required energy',14,500)
(ROOT/'example.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
