"""Make a standalone chart of assignment and export-cap sensitivity."""
import csv
from fractions import Fraction

dark,teal,rust='#1a3047','#006956','#b14a26'
print('<svg width="860" height="585" viewBox="0 0 860 585" xmlns="http://www.w3.org/2000/svg">')
print('<rect width="860" height="585" fill="white"/><g font-family="DejaVu Sans,sans-serif">')


def text(x,y,s,size=15,color=dark,align='start'):
    print(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{align}">{s}</text>')


def line(x,y,a,b,color='#d8dfe5',w=1):
    print(f'<path d="M{x} {y}L{a} {b}" fill="none" stroke="{color}" stroke-width="{w}"/>')


def rect(x,y,w,h,color):
    print(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')


with open('scenarios.csv') as f:
    row=next(r for r in csv.DictReader(f) if r['plant']=='63913' and r['year']=='2025' and r['cap_fraction']=='1.0')
text(25,33,'A    Same PV and battery ratings, different recovery',22)
text(25,62,'Four hypothetical 50 MW AC inverter branches behind a 200 MW export limit')
for i in range(4):
    x=213+i*115
    text(x+53,101,'65 MW DC',15,dark,'middle')
    line(x+53,111,x+53,232,'#dfe6ec',2)
text(25,101,'PV per branch')
text(748,101,'Shifted energy',15,dark,'middle')
for j,(label,cap,tag,color) in enumerate([('Even allocation',[12.5]*4,'high',teal),('Concentrated',[50,0,0,0],'low',rust)]):
    y=129+66*j
    text(25,y+21,label,16)
    for i,amount in enumerate(cap):
        x=213+i*115
        rect(x,y,106,32,'#edf1f5')
        rect(x,y,106*amount/50,32,color)
        text(x+(66 if amount==12.5 else 53),y+21,f'{amount:g} MW',15,'white' if amount==50 else dark,'middle')
    text(748,y+22,f"{float(row[tag]):g} MWh",20,color,'middle')
text(25,260,'Colored bars show battery power per branch. Both layouts have 50 MW and 200 MWh of storage.',14)
line(25,281,830,281)
text(25,317,'B    How many rating sets allow a gap of at least 20%?',22)
text(25,344,'2025 tightly coupled sample, 48 records. The chart enlarges the upper end of the cap range.')
with open('caps.csv') as f:
    rows=list(csv.DictReader(f))
segments=[r['intervals'] for r in rows if r['intervals']]
assert all(s.endswith(',1]') and s.startswith('[') and ' ' not in s for s in segments)
points=sorted(float(Fraction(s[1:].split(',')[0])) for s in segments)
X=lambda g:80+(g-.8)*3500
Y=lambda n:509-6.1*n
for n in [0,5,10,15,20]:
    text(61,Y(n)+5,n,14,dark,'end')
    line(X(.8),Y(n),X(1),Y(n))
for g in [.8,.85,.9,.95,1.]:
    text(X(g),535,str(round(g*100)),15,dark,'middle')
for j,(a,b) in enumerate(zip([.8]+points,points+[1.])):
    line(X(a),Y(j),X(b),Y(j),teal,3)
    if b<1:
        line(X(b),Y(j),X(b),Y(j+1),teal,3)
for g in [.9,.95,1.]:
    n=sum(v<=g for v in points)
    print(f'<circle cx="{X(g)}" cy="{Y(n)}" r="5" fill="{rust}"/>')
    text(X(g)+12,Y(n)+(20 if g<1 else 4),n,16,rust)
text(430,568,'Shared export limit (% of PV AC nameplate)',16,dark,'middle')
print('</g></svg>')
