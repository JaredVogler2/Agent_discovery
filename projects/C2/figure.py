"""Draw the aligned baseline and one maximizing timetable for counts (2,3,5)."""
import csv
from pathlib import Path
from fractions import Fraction as Q

data=next(r for r in csv.DictReader(open('phases.csv')) if r['counts']=='2 3 5')
assert int(data['ticks'])==30
ink='#132f47'
secondary='#455e71'
blue='#17648c'
orange='#ae461b'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="860" height="632" viewBox="0 0 860 632">',
     '<title>Two hourly timetables with 2, 3 and 5 trips per line</title>',
     '<rect width="860" height="632" fill="white"/>']

def label(x,y,s,size=15,color=ink,anchor='start',weight=400):
    out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')

def line(a,y,b,z,color):
    out.append(f'<line x1="{a}" y1="{y}" x2="{b}" y2="{z}" stroke="{color}"/>')

def x(t):return 132+11*t

label(30,36,'One shared departure can reduce the average wait',24,weight=700)
label(30,62,'Dots mark departures. Triangle height gives the remaining wait in minutes at each arrival time.',15,secondary)
for y,tag,title,color,phase in [
    (104,'aligned','A   All three lines coincide at minute 0',blue,[0]*3),
    (369,'worst','B   Separate pairs coincide at minutes 0 and 30',orange,list(map(int,data['phase'].split())))]:
    times=[]
    for i,(step,p) in enumerate(zip([30,20,12],phase)):
        b=y+27+22*i
        label(116,b+5,f'{60//step} trips / h',14,secondary,'end')
        line(x(0),b,x(60),b,'#bbccd4')
        for t in range(2*p,60,step):
            times.append(t)
            out.append(f'<circle cx="{x(t)}" cy="{b}" r="5" fill="{color}"/>')
    times.sort()
    pairs=list(zip(times,times[1:]+[60]))
    S=sum((a-b)**2 for a,b in pairs)
    assert times[0]==0 and S==4*int(data[tag])
    seconds=Q(S,2)
    assert seconds.denominator==1
    m,s=divmod(int(seconds),60)
    label(30,y,title,17,color,weight=700)
    label(792,y,f'Mean wait   {m} min {s} s',17,color,'end',700)
    base=y+191
    for gap in [0,6,12]:
        b=base-7*gap
        label(116,b+4,str(gap),13,secondary,'end')
        line(x(0),b,x(60),b,'#cbd9e1')
    for a,b in pairs:
        if a==b:continue
        top=base-7*(b-a)
        out.append(f'<path d="M{x(a)} {base} V{top} L{x(b)} {base} Z" fill="{color}" fill-opacity=".18" stroke="{color}" stroke-width="1.6"/>')
    for t in range(0,61,10):label(x(t),base+20,str(t),13,secondary,'middle')
label(462,608,'Arrival time within the repeating hour (minutes)',15,ink,'middle',700)
Path('figure.svg').write_text('\n'.join(out+['</svg>'])+'\n')
