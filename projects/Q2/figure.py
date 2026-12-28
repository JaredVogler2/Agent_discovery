"""Draw network geometry and the strain-cap sensitivity from saved tables."""
import csv
def load(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))
sites=load('design')
values=load('gradient')
ink='#22384d'
orange='#af4c19'
teal='#006d70'
gray='#bcc7ce'
with open('figure.svg','w') as f:
    def add(s): print(s,file=f)
    def text(x,y,s,size=15,bold=400,anchor='start',color=ink):
        add(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{bold}" text-anchor="{anchor}">{s}</text>')
    def line(x,y,u,v,c=gray,w=1):
        add(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
    def dot(x,y,c,r):
        add(f'<circle cx="{x}" cy="{y}" fill="{c}" r="{r}"/>')
    add('<svg xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans,sans-serif" viewBox="0 0 1030 600"><rect width="1030" height="600" fill="#fcfbf8"/>')
    text(30,40,'Which eight stations best separate a fault step from equipment jumps?',23,700)
    text(30,71,'Parkfield-area coordinates with synthetic slip, allowing one arbitrary station offset in each explanation',16)
    text(34,117,'A    Position relative to the fault',19,700)
    text(526,117,'B    Effect of permitted background strain',19,700)
    def X(v):return 245+3.35*v
    def Y(v):return 322-3.35*v
    for z in (-50,-25,0,25,50):
        line(X(z),Y(-50),X(z),Y(50),ink if not z else gray,1.6 if not z else 0.75)
        line(X(-50),Y(z),X(50),Y(z))
        text(X(z),514,z,14,400,'middle')
        text(66,Y(z)+5,z,14,400,'end')
    for r in sorted(sites,key=lambda x:int(x['peak'])+int(x['spread'])):
        x,y=X(float(r['normal'])),Y(float(r['along']))
        a,b=int(r['peak']),int(r['spread'])
        if a:dot(x,y,orange,7 if b else 5)
        if b:dot(x,y,teal,4 if a else 5)
        if not (a or b):dot(x,y,'#8e9faa',2.5)
    text(245,540,'Fault-normal position (km)',15,400,'middle')
    add('<text x="22" y="322" font-size="15" text-anchor="middle" transform="rotate(-90 22 322)" fill="#22384d">Along strike (km)</text>')
    def U(x):return 573+410*x
    def V(y):return 490-6.7*(y-20)
    for z in range(20,71,10):
        line(U(0),V(z),U(1),V(z))
        text(560,V(z)+5,z,14,400,'end')
    for z in [0,.2,.4,.6,.8,1]:
        line(U(z),V(20),U(z),V(70))
        text(U(z),514,z,14,400,'middle')
    line(U(.4196),V(20),U(.4196),V(70),ink,1.6)
    text(U(.4196)+8,180,'≈0.420',15,600)
    for name,c in [('peak',orange),('spread',teal)]:
        for r in values:
            if r['design']!=name or r['cap']=='free' or float(r['cap'])>1:continue
            x=U(float(r['cap']))
            y1,y2=[V(float(r[k])) for k in ('low','high')]
            line(x,y1,x,y2,c,3)
            dot(x,(y1+y2)/2,c,5)
    text(778,540,'Symmetric gradient cap (mm/km)',15,400,'middle')
    add('<text x="520" y="322" font-size="15" text-anchor="middle" transform="rotate(-90 520 322)" fill="#22384d">Critical slip (mm)</text>')
    for x,c,name in [(45,orange,'Peak'),(145,teal,'Spread'),(260,orange,'Both'),(358,'#8e9faa','Other')]:
        dot(x,574,c,7 if name=='Both' else 5)
        if name=='Both':dot(x,574,teal,4)
        text(x+13,579,name)
    text(516,579,'Lower thresholds are better. The line marks the crossover bracket.',14)
    add('</svg>')
