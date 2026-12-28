from itertools import combinations
from fractions import Fraction
import csv
from collections import Counter

J=range(-8,9)
widths=[(1,2),(3,4),(4,5),(9,10),(19,20),(39,40)]
kernel=[[a**(r*r)*b**(256-r*r) for r in range(17)] for a,b in widths]
def check(w):
    pos,neg=[],[]
    for i,row in enumerate(kernel):
        scores=sorted((sum(n*row[abs(k-j)] for j,n in w),k) for k in J)
        top,k=scores[-1]
        gap=Fraction(top-scores[-2][0],top)
        if k and gap:
            (pos if k>0 else neg).append((gap,i,k))
    return max(((min(g,h),-min(i,j),-max(i,j),x,y) for g,i,x in pos for h,j,y in neg),default=(0,))

best=None
counts=Counter()
for r in range(4,17):
    for cols in combinations([j for j in J if j],r):
        if sum(cols):continue
        counts['eligible']+=1
        result=check([(j,1) for j in cols+(0,)])
        if result[0]:
            counts['unique']+=1
            counts['1%']+=int(result[0]>=Fraction(1,100))
            if result[0]>=Fraction(1,200):
                counts['0.5%']+=1
                code=sum(1<<(8+j) for j in cols+(0,))
                item=(result[0],-code,result[1:],cols)
                if best is None or item>best:best=item
print(counts)
if best: print(float(best[0]),best[1:])

panel=Counter()
with open('masks.csv') as f:
    for basin,date,s in list(csv.reader(f))[1:]:
        weights=[(j,s[8+j::17].count('1')) for j in J if '1' in s[8+j::17]]
        if len(weights)>=5 and s.count('1')>=17:
            panel[basin,date[:4],'eligible']+=1
            if check(weights)[0]>=Fraction(1,200):
                panel[basin,date[:4],'flip']+=1
                print(basin,date)
print(sorted(panel.items()))
