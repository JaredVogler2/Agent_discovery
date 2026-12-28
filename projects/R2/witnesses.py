"""Verify feasible long-record counts without importing the main solver."""
import csv
from fractions import Fraction as F
from collections import Counter
with open('input.csv') as f:
    source={r['row']:r for r in csv.DictReader(f)}
seen=set()
diff=Counter()
with open('exact.csv') as f:
    for row in csv.DictReader(f):
        k=row['row']
        r=source[k]
        N=int(r['N'])
        g=int(row['T'])-5
        assert (k,g) not in seen
        seen.add((k,g))
        def pair(s):
            n=int(F(r['F'+s])*N+F(1,2))
            return n,F(r['D'+s])*N-5*n
        tot,a,b=map(pair,['','noM','noL'])
        cross=int(row['n_intersection']),F(row['x_intersection'])
        def minus(x,y):return tuple(i-j for i,j in zip(x,y))
        cells=[cross,minus(a,cross),minus(b,cross),minus(minus(tot,a),minus(b,cross))]
        count=0
        for c,x in cells:
            if not c:
                assert x==0
                continue
            assert c>0 and x>0
            if x>=g*c:
                count+=c
            else:
                long=(x.numerator-1)//(g*x.denominator)
                assert 0<(x-g*long)/(c-long)<g
                count+=long
        assert count==int(row['max_records'])
        assert min(N,count//2)==int(row['max_accounts'])
        diff[g+5,int(row['upper_slack_accounts'])]+=1
assert len(seen)==581*4
print(len(seen),sorted(diff.items()))
