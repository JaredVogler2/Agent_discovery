"""Sharp annual ranking limits for arbitrary binary completions."""
import csv
from itertools import combinations_with_replacement, product, pairwise
from collections import defaultdict
from calendar import isleap


def risks(box):
    lo=sum(a for a,b in box)
    hi=sum(b for a,b in box)
    for a,b in box:
        relaxed=(b>0 and lo<0) or (a<0 and hi>0)
        possible=(b>0 and lo-a+max(a,1)<0) or (a<0 and hi-b+min(b,-1)>0)
        forced=(a>0 and hi<0) or (b<0 and lo>0)
        yield possible,forced,relaxed


def test():
    checks=false=0
    for box in product(combinations_with_replacement(range(-2,3),2),repeat=3):
        completions=list(product(*(range(l,h+1) for l,h in box)))
        for i,(p,f,r) in enumerate(risks(box)):
            rev=[x[i]*sum(x)<0 for x in completions]
            assert (any(rev),all(rev))==(p,f) and (not p or r)
            checks+=1
            false+=r and not p
    print('Synthetic phase tests, false positives under relaxation',checks,false)


def field():
    records=defaultdict(list)
    with open('snapshot/categories.csv') as f:
        for r in csv.DictReader(f):
            s,y=r['station'],int(r['utc_day'][:4])
            records[s,y].append(r['codes'])
    assert len(records)==12
    intervals={}
    for (s,y),codes in records.items():
        stream=''.join(codes)
        assert len(stream)==240*(365+isleap(y))
        intervals[s,y]=[]
        for j in range(10):
            phase=stream[j::10]
            low=sum(phase.count(c) for c in '234')
            intervals[s,y].append((low,low+phase.count('?')))
    with open('gaps.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('A B year minute phase_low phase_high ref_low_tenths ref_high_tenths possible forced relaxed'.split())
        for s,t in pairwise(sorted({station for station,y in records})):
            for y in range(2022,2025):
                box=[(a-d,b-c) for (a,b),(c,d) in zip(intervals[s,y],intervals[t,y])]
                lo,hi=map(sum,zip(*box))
                risk=list(risks(box))
                for j,((a,b),r) in enumerate(zip(box,risk)):
                    w.writerow([s,t,y,6*j,a,b,lo,hi,*map(int,r)])
                print(s,t,y,lo,hi,*map(sum,zip(*risk)))


if __name__=='__main__':
    test()
    field()
