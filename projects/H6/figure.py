"""Draw the intact-interval artifact and the corrected minimax curves."""
from inputs import ROOT,F
from bounds import coefficients,f
from corrected import corrected
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1020 435">',
     '<rect width="1020" height="435" fill="white"/>',
     '<g font-family="sans-serif" fill="#15304e">']

def text(x,y,s,size=14,weight=400,anchor='start'):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>')

def line(points,color='#d1d9dd',width=1):
    v=' '.join(f'{x:.3f},{y:.3f}' for x,y in points)
    svg.append(f'<polyline points="{v}" stroke="{color}" stroke-width="{width}" fill="none"/>')

text(30,36,'An apparent pulse can occur before deposition pauses',24,650)
text(30,65,'Rate is measured relative to constant deposition. In panel B the cubic fit can vary with bin width.',16)
text(30,107,'A    Instantaneous rate on an intact interval',17,650)
text(530,107,'B    Smallest attainable maximum bin rate',17,650)
teal,orange,gray='#027474','#b34c20','#687995'
for pane,(x0,ymin,ymax) in enumerate(((66,0,1.5),(560,.7,1.2))):
    X=lambda x:x0+399*x
    Y=lambda y:355-205*(y-ymin)/(ymax-ymin)
    for i in range(6):
        x=i/5
        y=ymin+x*(ymax-ymin)
        line([(X(0),Y(y)),(X(1),Y(y))])
        text(X(0)-10,Y(y)+4,f'{y:.1f}',13,400,'end')
        text(X(x),377,f'{x:.1f}',13,400,'middle')
    line([(X(0),Y(1)),(X(1),Y(1))],gray,2)
    labels=['Direct','Inverted','True'] if pane==0 else ['H/g = 4','H/g = 0','H/g = 2']
    for j,(color,name) in enumerate(zip((teal,orange,gray),labels)):
        a=X(j*.34)
        line([(a,130),(a+26,130)],color,3)
        text(a+32,135,name)
        if j==2:
            continue
        points=[]
        for i in range(401):
            v=i/400
            if pane==0:
                alpha,c=coefficients(1,4,name.lower())
                deriv=2*v-3*v*v
                points.append((X(v-alpha*f(v)),Y(1+c*deriv/(1-alpha*deriv))))
            else:
                y=corrected([F(1,5),F(1)][j],F(i,400))[0]
                points.append((X(v),Y(float(y))))
        line(points,color,3)
    text(X(.5),409,'Age within flank, g = 1 and H = 4' if pane==0 else 'Bin width relative to flank duration',15,550,'middle')
(ROOT/'pulse.svg').write_text('\n'.join(svg+['</g></svg>'])+'\n')
