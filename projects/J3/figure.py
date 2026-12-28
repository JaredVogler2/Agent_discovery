"""Plot all primary reversals with fixed-weight penalty ranges."""
import csv
rows=[r for r in csv.DictReader(open('primary.csv')) if int(r['reversal'])]
assert len(rows)==8
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="548" viewBox="0 0 960 548">',
     '<rect width="960" height="548" fill="white"/>',
     '<g font-family="DejaVu Sans,sans-serif" fill="#143453">']
def text(x,y,label,size=15,anchor='start',bold=400):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{bold}" font-size="{size}">{label}</text>')
def line(x,y,X,Y,color,width=1):
    svg.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{color}" stroke-width="{width}"/>')
def dot(x,y,base):
    if base:svg.append(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="#135677"/>')
    else:svg.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#b94415" stroke="white"/>')
def pos(v):return round(390+17*float(v),2)
text(24,36,'Eight carrier comparisons change sign at a six-hour cancellation loss',22,bold=700)
dot(30,70,True)
text(45,75,'Completed only')
dot(210,70,False)
text(224,75,'Six hours')
line(338,70,380,70,'#dca17b',6)
text(391,75,'Any 3–12 hours per cell, equal weights')
text(24,113,'Pair',bold=700)
text(865,113,'Failed omission',14,'middle',700)
for v in range(-15,21,5):
    x=pos(v)
    line(x,128,x,470,'#607688' if v==0 else '#dde5e9',2 if v==0 else 1)
    text(x,113,v,14,'middle')
for i,row in enumerate(rows):
    y=148+i*43
    text(24,y+5,row['pair'],16,bold=700)
    line(pos(row['penalty_low']),y,pos(row['penalty_high']),y,'#dca17b',6)
    for k in ['baseline','loss360']:dot(pos(row[k]),y,k=='baseline')
    failed=[int(r['label']) for r in csv.DictReader(open('primary_omit.csv')) if r['pair']==row['pair'] and r['kind']=='month' and not int(r['persists'])]
    assert int(row['pass_route'])==int(row['routes'])
    text(865,y+5,{(): 'None',(1,):'January',(7,):'July'}[tuple(failed)],15,'middle')
text(24,500,'First carrier minus second, equivalent minutes. Negative values favor the first carrier.',15)
text(24,526,'All eight survive every single directed-route omission. The last column tests months at six hours.',14)
svg.append('</g></svg>')
open('figure.svg','w').write('\n'.join(svg)+'\n')
