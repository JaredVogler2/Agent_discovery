"""Registered synthetic search. Only prune nonpositive or inferior candidates."""
from model import *
import csv

def near(x):
    return math.floor(x+Q(1,2))

def valid(m,a):
    return m>0 and a[0][0]>=-400 and a[-1][1]<=400

def search(w,nominal=None,wide=None):
    if nominal is None:nominal=compute(0)
    if wide is None:wide=compute(w) if w else nominal
    dates={x:(c[0][0],c[-1][1]) for x,(c,b) in wide.items() if x in nominal and c[0][0]>lo and c[-1][1]<hi}
    best=None
    gaps=attempts=0
    for x,(start,end) in dates.items():
        for (_,a),(z,_) in pairwise(wide[x][1]):
            gaps+=1
            m=near((a+z)/2)
            l,u=m-z,m-a
            center=correct(nominal[x][1],m)
            if not valid(m,center):continue
            for offset in (20,10,5):
                # Overlap cannot exceed 2*offset+1. Outer enlargement only reduces edge guards.
                bound=min(offset+Q(1,2),min(-l,u)-offset+Q(1,2))
                if bound<=0 or best and bound<-best[0]:continue
                for firstlow in (False,True):
                    early,late=[],[]
                    for y,(s,e) in dates.items():
                        if e<start and end-s<=2500:
                            low=firstlow
                            block=early
                        elif s>end and e-start<=2500:
                            low=not firstlow
                            block=late
                        else:continue
                        nom=nominal[y][1]
                        outer=wide[y][1]
                        h=near(nom[0][0]+offset if low else nom[-1][1]-offset)
                        guard=u-(h-outer[0][0]) if low else (h-outer[-1][1])-l
                        if guard<=0 or best and guard<-best[0]:
                            continue
                        cor=correct(nom,h)
                        if not valid(h,cor):continue
                        bound=min(guard,width(center,cor)/2)
                        if bound>0 and (not best or bound>=-best[0]):
                            block.append((y,h,cor,bound))
                    for i,f,c1,s1 in early:
                        for j,h,c3,s3 in late:
                            span=dates[j][1]-dates[i][0]
                            if span>2500:continue
                            attempts+=1
                            score=min(s1,s3,width(c1,c3)/2)
                            key=(-score,span,((i,f),(x,m),(j,h)))
                            if score>0 and (not best or key<best):
                                best=key
    return len(dates),gaps,attempts,best

if __name__=='__main__':
    count,gaps,attempts,best=search(Q(1))
    print(count,gaps,attempts,best)
    with open('candidate.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['x','m'])
        if best:out.writerows(best[2])
