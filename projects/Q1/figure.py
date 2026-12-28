"""Draw exact rational intervals after converting to SVG display positions."""
import csv
from fractions import Fraction
rows=list(csv.DictReader(open('details.csv')))
def pos(x):
    return 494+float(x)*1.74
with open('figure.svg','w') as f:
    def put(s):print(s,file=f)
    def label(x,y,s,size=15,w=400,anchor='start'):
        put(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}">{s}</text>')
    put('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 626" font-family="DejaVu Sans, sans-serif" fill="#193346"><rect width="900" height="626" fill="#fbfaf7"/>')
    label(25,35,'The same synthetic dates under three uncertainty models',23,700)
    label(25,63,'Each bar shows possible corrections for one stratum. A vertical line must meet all three.')
    for n,(name,title) in enumerate([('nominal','A    Mean curves only · no joint value'),('outer','B    Independent curve errors · ΔR = 0 works'),('mixture','C    Shared marine error · exclusion even in the enlarged set')]):
        y=102+n*162
        label(25,y,title,17,700)
        for t in range(-200,201,50):
            color='#465e69' if t==0 else '#d2dadd'
            put(f'<path d="M{pos(t)} {y+14} v91" stroke="{color}" stroke-dasharray="4 3"/>')
            if n==2:label(pos(t),y+130,str(t),14,400,'middle')
        for i,r in enumerate([z for z in rows if z['case']=='shared1' and z['kind']==name]):
            YY=y+22+30*i
            label(25,YY+11,r['x']+' / '+r['m'],15)
            for z in r['corrections'].split():
                a,b=map(Fraction,z.split(':'))
                color=['#156375','#b75421','#30518a'][i]
                put(f'<rect x="{pos(a)}" y="{YY}" width="{pos(b)-pos(a)}" height="14" fill="{color}"/>')
        if n==1:
            put(f'<path d="M{pos(0)} {y+14} v91" stroke="#111" stroke-width="3"/>')
        else:
            lo,hi=(-9.75,1497/155) if n==0 else (-622/55,533/50)
            put(f'<rect x="{pos(lo)}" y="{y+15}" width="{pos(hi)-pos(lo)}" height="89" fill="none" stroke="#111" stroke-width="1.8"/>')
    label(25,590,'Left labels give terrestrial / marine readings. Horizontal axis in radiocarbon years.',15)
    label(25,614,'A and B use ΔR. C uses D = ΔR + 60v. Outlines mark the overlap of the first and third strata.',15)
    put('</svg>')
