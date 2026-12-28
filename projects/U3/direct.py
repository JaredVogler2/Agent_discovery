"""Independent matching under unrestricted withdrawals. Units are persons."""
from collections import defaultdict
import csv
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
from fractions import Fraction
data=defaultdict(list)
with open('inputs/panel.csv') as f:
    for r in csv.DictReader(f):
        data[r['code']].append((int(r['stock']),int(r['hires'])))
def solve(values,stress):
    n=len(values)-1
    v=[s if not stress else s*11//10+500 for s,h in values]
    d=[h if not stress else max(0,h*9//10-500) for s,h in values[1:]]
    denom=sum(h if not stress else h*11//10+500 for s,h in values[1:])
    need=[h-h//10 for h in d]
    naive=sum(max(0,m-v[i]-v[i+1]) for i,m in enumerate(need))
    edges=[(0,i+1,m) for i,m in enumerate(need)]
    edges.extend((i+1,n+1+i+k,m) for i,m in enumerate(need) for k in (0,1))
    edges.extend((n+1+i,2*n+2,s) for i,s in enumerate(v))
    a,b,c=zip(*edges)
    g=csr_matrix((c,(a,b)),shape=(2*n+3,)*2)
    lost=sum(need)-int(maximum_flow(g,0,2*n+2).flow_value)
    return Fraction(lost,denom),Fraction(naive,denom)

p=q=0
for code,values in sorted(data.items()):
    assert len(values)==121
    m,r=solve(values,False)
    s,_=solve(values,True)
    print(code,*(round(float(v)*100,5) for v in (m,r,m-r,s)))
    if code!='000000':
        p+=m-r>=Fraction(1,20)
        q+=s>=Fraction(1,20)
print(p,q)
