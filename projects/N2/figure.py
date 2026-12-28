"""Zoom into the region containing the registered 5% tolerance. Standard library."""
import csv
from fractions import Fraction as Q
from pathlib import Path

rows=list(csv.DictReader(open('sweep.csv')))
ink='#183242'
orange='#ad4215'
blue='#085f83'
grid='#d9e5e9'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="880" height="644" viewBox="0 0 880 644">',
     '<title>Changes in required stage drift as flow tolerance varies</title>',
     '<rect width="880" height="644" fill="white"/>']


def label(x,y,text,n=15,c=ink,anchor='start',w=400):
    out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{n}" fill="{c}" text-anchor="{anchor}" font-weight="{w}">{text}</text>')


def line(x,y,a,b,c=grid,width=1,dash='none'):
    out.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{a:.2f}" y2="{b:.2f}" stroke="{c}" stroke-width="{width}" stroke-dasharray="{dash}"/>')


def X(e):return 97+100*(100*float(e)-3)


label(22,34,'How much vertical change is unavoidable?',23,w=700)
label(22,61,'Minimum rate in feet per day, allowing ±0.02 ft of stage error. Vertical dashed line marks ±5% flow.')
for y,title,div,traces in [
    (117,'A    Primary flood seasons · free deformation F',.05,
     [('07289000','F',orange,'Vicksburg 2011'),('06813500','F',blue,'Rulo 2011')]),
    (378,'B    Selected preceding year · Omaha 2010',.008,
     [('06610000','C',orange,'Common shift C'),('06610000','F',blue,'Free F')])]:
    label(28,y-20,title,16,w=700)
    for j in range(4):
        yy=y+57*(3-j)
        line(97,yy,797,yy)
        label(82,yy+5,f'{j*div:.3f}',14,anchor='end')
    for j in range(3,11):
        x=X(j/100)
        line(x,y,x,y+171,ink if j==5 else grid,1.3 if j==5 else 1,'4 4' if j==5 else 'none')
        label(x,y+191,str(j),14,anchor='middle')
    for i,(site,m,color,name) in enumerate(traces):
        label(514+151*i,y-20,name,15,color,w=700)
        step=[]
        for r in rows:
            if r['year']!=('2010' if site=='06610000' else '2011'):continue
            if r['site']!=site or r['kind']!='open' or Q(r['right'])<=Q(3,100):continue
            a=X(max(Q(3,100),Q(r['left'])))
            b=X(Q(r['right']))
            z=y+171-57*float(Q(r[m]))/div
            assert z>=y,(site,m,r)
            if step and step[-1][2]==z:step[-1][1]=b
            else:step.append([a,b,z])
        for k,(a,b,z) in enumerate(step):
            line(a,z,b,z,color,4 if i==0 else 2.5,'none' if i==0 else '8 3')
            if k+1<len(step):
                line(b,z,b,step[k+1][2],color,1)
                out.append(f'<circle cx="{b:.2f}" cy="{z:.2f}" r="3" fill="{color}"/>')
label(447,605,'Relative discharge tolerance on each side (%)',16,anchor='middle',w=700)
label(447,631,'At each drop the higher rate still applies at the boundary. The two Omaha rates coincide after 6.78% (rounded).',14,anchor='middle')
Path('figure.svg').write_text('\n'.join(out+['</svg>'])+'\n')
