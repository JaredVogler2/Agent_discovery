"""Plot the independently maximizing traces of the registered disjoint example."""
import csv, gzip
from itertools import accumulate
from pathlib import Path
with gzip.open('raw.csv.gz','rt') as f:
    row=next(r for r in csv.DictReader(f) if (r['lengths'],r['A'],r['a'],r['b'])==('3 3 3','-1 1 1','2','3'))
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 425" width="840" height="425">',
     '<rect width="840" height="425" fill="white"/><g font-family="DejaVu Sans,sans-serif" fill="#152849">']
def text(x,y,s,size=14):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}">{s}</text>')
def line(x,y,X,Y,color,width=1):
    svg.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{color}" stroke-width="{width}"/>')
text(30,32,'The highest peak and deepest trough require different traces',21)
text(30,57,'Same signed bin energies (−1, +1, +1) and zero final drift. Internal energy changes by +2 or −3.')
for i in range(-6,4):
    y=175-25*i
    line(67,y,769,y,'#dce2ea' if i else '#778799')
    text(39,y+5,str(i))
for i in range(10):
    x=67+i*78
    if i%3==0:line(x,92,x,333,'#708096')
    text(x-5,351,str(i))
text(389,374,'Time (ticks)')
for k,(name,color,label) in enumerate([('peak_trace','#b3411e','Peak +3'),('trough_trace','#00706b','Trough −6')]):
    states=list(accumulate((dict(C=2,I=0,D=-3)[x] for x in row[name]),initial=0))
    for i,(x,y) in enumerate(zip(states,states[1:])):
        line(67+i*78,175-25*x,145+i*78,175-25*y,color,3)
    line(75+180*k,399,110+180*k,399,color,4)
    text(121+180*k,404,label)
text(442,404,'Common initial charge requires capacity 9.')
text(67,82,'Cumulative change in stored energy')
svg.append('</g></svg>')
Path('figure.svg').write_text('\n'.join(svg)+'\n')
