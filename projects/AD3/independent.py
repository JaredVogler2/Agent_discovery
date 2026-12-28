"""Condition on the location of the final A-only label, working bottom up."""
from fractions import Fraction as Q
from itertools import permutations
from math import comb
from collections import defaultdict
import csv

rows=list(csv.DictReader(open('windows.csv')))
eligible=[i for i in rows[0] if i.isdigit() and any(int(r[i]) and 500<=float(r['lo']) and float(r['hi'])<800 for r in rows)]
raw=[(Q(r['lo']),Q(r['hi']),{i for i in eligible if r[i]=='1'}) for r in rows
     if 800<=float(r['lo']) and float(r['hi'])<=1007]
merged=defaultdict(set)
for l,h,s in raw:merged[l,h]|=s

def evaluate(data,A,B):
    joint=max((h for l,h,s in data if {A,B}<=s),default=-1)
    d=sorted((h,l,A in s) for l,h,s in data if (A in s)!=(B in s))
    last=max([joint]+[h for h,l,a in d if a])
    t=sum(l>last for h,l,a in d if not a)
    n=len(d)
    a=sum(z for h,l,z in d)
    if t==0 or a==0 or a==n:return t,n,n-a,Q(1),Q(1),Q(1)
    allowed=[j for j,(h,l,_) in enumerate(d)
             if sum(lo>max(h,joint) for hi,lo,_ in d)>=t]
    assert allowed==list(range(len(allowed)))
    good=sum(comb(j,a-1) for j in allowed)
    p=Q(good,comb(n,a))
    dp=[Q(1)]+[Q(0)]*a
    for i in range(n):
        for j in range(a,0,-1):
            dp[j]+=dp[j-1]*(1 if i in allowed else Q(1,2))
    return t,n,n-a,p,good/dp[a],Q(comb(n-t,a),comb(n,a))

with open('independent.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['mode','A','B','T','n','b','p1','p2','naive'])
    for mode,data in [('raw',raw),('merged',[(l,h,s) for (l,h),s in merged.items()]),
                      ('mid', [((l+h)/2,(l+h)/2,s) for l,h,s in raw])]:
        vals=[]
        for A,B in permutations(eligible,2):
            row=evaluate(data,A,B)
            w.writerow([mode,A,B,*row])
            vals.append(row[3:])
        print(mode,len(eligible),len(data),len(vals))
        for col in zip(*vals):
            p=sorted(col)
            print(sum(x<=Q(1,20) for x in p),
                  next((j for j,v in enumerate(p) if v*(len(p)-j)>Q(1,20)),len(p)),p[0])
