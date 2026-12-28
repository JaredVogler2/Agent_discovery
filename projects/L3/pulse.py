"""Registered rectangular thermal pulse check."""
from itertools import groupby,product
import csv

def predicted(n,k,w,h):
    if h==0:
        return w
    if w<k*h:
        return max(0,w-(k-1)*h)
    return w+(n-2*k+1)*h

def simulate(n,k,w,h):
    # With positive level 2n-2k+1, negative level 1-2k,
    # the mean is twice occupancy minus (2k-1).
    days=range((n-1)*h+w)
    mean=[sum((2*n if 0<=t-i*h<w else 0)+1-2*k for i in range(n)) for t in days]
    return max((len(list(group)) for flag,group in groupby(mean,lambda x:x>0) if flag),default=0)

if __name__=='__main__':
    total=0
    with open('pulse.csv','w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['n','k','w','h','predicted','observed'])
        for n in range(1,13):
            for k,w,h in product(range(1,n+1),range(1,13),range(9)):
                p,o=predicted(n,k,w,h),simulate(n,k,w,h)
                out.writerow([n,k,w,h,p,o])
                assert p==o
                total+=1
    print('tests',total)
    for k in range(1,7):
        print('n=6 k=',k,'max (days,w,h)',max((simulate(6,k,w,h),w,h) for w in range(1,5) for h in range(9)))
