"""Nominal R2 check in exact integer thousandths of a minute."""
from fractions import Fraction as F
import csv
from collections import Counter
tab=Counter()
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def value(z):return min(475000*z[0],z[1])
def usable(z):
    count,extra=z
    return (count>=2 and extra>0) or count==extra==0
with open('input.csv') as f:
    for r in csv.DictReader(f):
        if not all(r[k] for k in ['D','F','DnoM','FnoM','DnoL','FnoL','N']):continue
        n=F(r['N'])
        if n<=0 or n.denominator!=1:continue
        z=[]
        for suff in ('','noM','noL'):
            frequency=F(r['F'+suff])
            c=int(frequency*n+F(1,2))
            if abs(c/n-frequency)>F(1,2000):break
            z.append((c,1000*n*F(r['D'+suff])-5000*c))
        else:
            total,m,l=z
            if not all(map(usable,[m,l,sub(total,m),sub(total,l)])):continue
            best=min(value(a)+value(sub(total,a)) for a in (m,l))
            freq,pooled,split=[min(1,F(w,950000*n)) for w in [475000*total[0],value(total),best]]
            finite=[min(n,int(w//950000)) for w in (475000*total[0],value(total),best)]
            tab["finite F"]+=20*(finite[0]-finite[2])>=n
            tab["finite P"]+=100*(finite[1]-finite[2])>=n
            if (20*(finite[0]-finite[2])>=n)!=(freq-split>=F(1,20)):
                print(r["row"],n,freq-split,(finite[0]-finite[2])/n)
            tab['eligible']+=1
            tab['frequency gain']+=freq-split>=F(1,20)
            tab['split gain']+=pooled-split>=F(1,100)
print(sorted(tab.items()))
