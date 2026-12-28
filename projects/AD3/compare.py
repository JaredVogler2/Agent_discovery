"""Compare the second analysis with explicit handling of the absent-A convention."""
import csv
from fractions import Fraction as F
from collections import Counter
with open('independent.csv') as f:
    independent={(r['mode'],r['A'],r['B']):r for r in csv.DictReader(f)}
with open('windows.csv') as f:
    rows=[r for r in csv.DictReader(f) if r['block']=='test']
different=Counter()
with open('pairs.csv') as f:
    total=0
    for r in csv.DictReader(f):
        a,b=r['A'],r['B']
        mode=r['mode']
        q=independent.pop((dict(main='raw',merge='merged',midpoint='mid')[mode],a,b))
        total+=1
        for k,j in [('A','A'),('B','B'),('n','discordant'),('b','B_only'),('p1','p1'),('p2','p2'),('naive','p_count')]:
            assert F(q[k])==F(r[j]),(r,q)
        if q['T']!=r['T']:
            assert all(int(x[a])==0 for x in rows) and r['T']=='0' and q['T']==q['b'] and q['p1']==r['p2']=='1'
            different[mode]+=1
        if mode=='main' and F(r['p1'])<=F(1,20)<F(r['p_count']):print('gain',r)
assert not independent
print('matched all probabilities and counts n,b',total,'T convention differences when A absent',dict(different))
