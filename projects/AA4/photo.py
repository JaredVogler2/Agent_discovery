"""Published silhouette check. Optional input page 14, 110 dpi gray PGM."""
from pathlib import Path
import sys,csv,math
import numpy as np

with open('pair.csv') as f:
    pair=next(csv.DictReader(f))
for key in ['min_deg','max_deg']:
    print(key,'trellis ratio',round(math.sqrt(1-math.sin(math.radians(float(pair[key])))),6))

if len(sys.argv)>1:
    with Path(sys.argv[1]).open('rb') as f:
        assert f.readline().strip()==b'P5'
        w,h=map(int,f.readline().split())
        assert f.readline().strip()==b'255'
        p=np.frombuffer(f.read(),dtype=np.uint8).reshape(h,w)
    assert (w,h) in [(936,1210),(935,1210)],(w,h)
    with open('spans.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['cutoff','x','first','last','span'])
        for value in [35,50,70]:
            for x in [*range(218,223),*range(453,482),*range(714,719)]:
                ys=np.flatnonzero(p[463:651,x]<value)+463
                out.writerow([value,x,int(ys[0]),int(ys[-1]),int(ys[-1]-ys[0]+1)])

rows=np.loadtxt('spans.csv',delimiter=',',skiprows=1,dtype=int)
for value in [35,50,70]:
    sample=rows[rows[:,0]==value]
    assert len(sample)==39 and np.all(sample[:,4]==sample[:,3]-sample[:,2]+1)
    center=np.median(sample[5:-5,4])
    end=np.median(np.r_[sample[:5,4],sample[-5:,4]])
    ratio=center/end
    print(value,'center/end',center,end,round(ratio,6),'ideal apparent angle',
          round(math.degrees(math.asin(1-ratio**2)),4))
