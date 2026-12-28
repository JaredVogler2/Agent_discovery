import csv
from itertools import groupby
import numpy as np
from infer import constraints


def endpoints(t,W,delta,keep):
    lo,hi = 0.,np.inf
    for i,Ti in enumerate(t):
        hi = min(hi,W[i,0]/(4*(Ti-80-delta)))
        for j,Tj in enumerate(t):
            gap = Tj-Ti+160+(0 if keep and i==j else 2*delta)
            assert gap != 0
            val = (W[j,1]-W[i,0])/(4*gap)
            if gap > 0:
                lo = max(lo,val)
            else:
                hi = min(hi,val)
    return lo,hi


def main():
    with open('inputs.csv') as file,open('timing.csv','w') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow('mode case naive_low naive_high low high'.split())
        for mode,data in groupby(csv.DictReader(file),key=lambda v:v['mode']):
            if mode=='static':
                continue
            widths = []
            for case,rows in groupby(data,key=lambda v:v['case']):
                rows = list(rows)
                t = [int(v['T']) for v in rows]
                W = np.array([constraints(v,0)[2] for v in rows])
                a = float(rows[0]['alpha'])
                l0,h0 = endpoints(t,W,60,False)
                l,h = endpoints(t,W,60,True)
                writer.writerow([mode,case,l0,h0,l,h])
                widths.append([l0,h0,l,h,a])
            l0,h0,l,h,a = np.array(widths).T
            print(mode,'covered',sum((l<=a+1e-7)&(h>=a-1e-7)),'tighter',sum(l>l0+1e-8),
                  'median width',round(np.median(h-l),6))
    W = np.array([[1800,3400],[4600,4600]])
    for keep in [False,True]:
        print('control',keep,*endpoints([200,400],W,60,keep))


if __name__=='__main__':
    main()
