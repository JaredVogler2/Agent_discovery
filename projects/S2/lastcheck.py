"""Selected-case timing and whole-Earth sufficient terminal sign check."""
import csv,sys
from pathlib import Path
data=Path(sys.argv[1])
def read(filename):
    with filename.open() as f:
        rows=list(csv.DictReader(f))
    d={r['Code']:r for r in rows}
    assert len(d)==len(rows)
    return d
starts=read(data/'efn.csv')
ends=read(data/'terminal.csv')
assert starts.keys()==ends.keys()
for row in csv.DictReader(open('witness.csv')):
    if row['model']!='primary': continue
    k=row['code']
    a,b=starts[k],ends[k]
    top,p=map(float,(a['H-beg'],a['H-max']))
    end,h,v,angle=map(float,(b['H-end'],b['Hvter'],b['Vter'],b['ZenDis']))
    assert top>end and end-.055<=p<=top+.055 and end-.055<=h<=top+.055
    radius=6378.137+h+.05
    cap=v+.05+radius*.00007292115
    print(k,'zenith<75',angle<75,'peak higher',p>h+.1,'peak lower',p<h-.1,
          'terminal below escape',cap**2*radius<2*398600.4418)
