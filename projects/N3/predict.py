"""One-row detector. Uses no timestamps, weather, background labels or other rows."""
import csv,sys
from decimal import Decimal as D

def assess(row,change=True):
    scores=[]
    for j in (1,2,3):
        post=sum(D(row[f't{t}_{j}']) for t in range(3,6))
        pre=sum(D(row[f't{t}_{j}']) for t in range(3)) if change else D(0)
        scores.append((post-pre,j))
    (low,k),(mid,_),(high,_) = sorted(scores)
    return mid-low,k,high-mid,low+mid+high

def calibrate():
    with open('events0.csv') as f:rows=list(csv.DictReader(f))
    with open('thresholds.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['method','n','threshold_x3'])
        for method in ('change','post'):
            scores=sorted(assess(row,method=='change')[0] for row in rows)
            cutoff=scores[(95*len(rows)-1)//100]
            w.writerow([method,len(rows),cutoff])

def apply(row,method,threshold):
    score,k,_,_=assess(row,method=='change')
    return k if score>threshold else 0

def predict():
    with open('thresholds.csv') as f:
        limits={r['method']:D(r['threshold_x3']) for r in csv.DictReader(f)}
    with open('challenge.csv') as source,open('predictions.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['id',*limits])
        for row in csv.DictReader(source):
            w.writerow([row['id'],*(apply(row,m,c) for m,c in limits.items())])

if __name__=='__main__':
    {'calibrate':calibrate,'predict':predict}[sys.argv[1]]()
