"""Prospective candidates. A 1 bit means row over column."""
from fractions import Fraction
import csv

def candidates(p,q):
    half=p+q
    m=2*half
    broad=set(range(0,2*q,2))
    widths=[int(i%half in broad) for i in range(m)]
    y=[int(i<half) for i in range(m)]
    x=[a^b for a,b in zip(y,widths)]
    def bits(u):
        return ''.join(map(str,u))
    for tag,flip in [('A',0),('B',1)]:
        rows=[[a,b^flip,1-a,1-(b^flip)] for a,b in zip(x,y)]
        yield p,q,tag,bits(widths),'1100',bits(v for row in rows for v in row)

if __name__=='__main__':
    ratios=sorted({Fraction(p,q) for q in range(1,9) for p in range(q+1,5*q//2+1)})
    with open('inputs.csv','w') as file:
        w=csv.writer(file,lineterminator='\n')
        w.writerow(['p','q','cell','rows_broad','cols_broad','row_major_bits'])
        for r in ratios:
            w.writerows(candidates(r.numerator,r.denominator))
