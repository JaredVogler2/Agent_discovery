from fractions import Fraction as Q
import csv
seen=set()
for row in csv.DictReader(open('family.csv')):
    k,M=int(row['k']),int(row['M'])
    T=(k-1)*M-1
    F=1/Q(min(M+1,T))
    r=(F+1/Q(T))/2 if k>2 else Q(M-2,(M-1)**2)
    s=F-r
    def z(t):
        if k>2:return -s*t
        return s*(-t+2*max(0,min(t,M)-1))
    for i in range(k):
        a=i*M
        b=((i+1)%k)*M+1
        assert z(a)-z(b)==1-r*abs(a-b)
    assert (F,1,r)==tuple(Q(row[f]) for f in ('F','C','R'))
    assert int(row['forecast_met'])==(k==2)
    assert (k,M) not in seen
    seen.add((k,M))
assert seen=={(k,M) for k in range(2,11) for M in (4,10,100)}
