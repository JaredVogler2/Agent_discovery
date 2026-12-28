import csv
from itertools import product
from collections import defaultdict

groups = defaultdict(dict)
with open('raw.csv') as f:
    for n,g,r,c,t in list(csv.reader(f))[1:]:
        key = int(n), int(g)
        sizes = tuple(map(int,r.split()))
        assert sizes not in groups[key]
        groups[key][sizes] = int(c), int(t)
print('n G cases strict max_improvement lower_path')
totals = [0,0,0]
for n in range(3,7):
    for g in range(5):
        cases = groups[n,g]
        assert cases.keys() == {r for r in product(range(g+1),repeat=n) if sum(r)>=g}
        improvements = []
        lower = 0
        for r,(cycle,path) in cases.items():
            v = sum(max(y-x,0) for x,y in zip(r,r[1:]+r[:1]))
            p = min(min(r),(sum(r)-g)//(n-1))
            assert cycle == max(v,g-p) and path <= cycle
            improvements.append(cycle-v)
            lower += path<cycle
        strict = sum(x>0 for x in improvements)
        print(n,g,len(cases),strict,max(improvements),lower)
        totals = [x+y for x,y in zip(totals,[len(cases),strict,lower])]
assert all(totals)
print('total cases, strict, lower path', *totals)
