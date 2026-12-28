"""Evaluate exact maxima at the primary nominal margins."""
import csv
from fractions import Fraction as Q
from collections import Counter
from sharp import sharp
from ledger import capacity

def read(name):
    with open(name) as f: return list(csv.DictReader(f))

rows={r['row']:r for r in read('input.csv')}
counts={r['row']:[int(r[k]) for k in ('C','CnoM','CnoL')]
        for r in read('audit.csv') if r['status']=='eligible'}
tally=Counter()
with open('exact.csv','w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['row','T','max_records','max_accounts','n_intersection','x_intersection','upper_slack_accounts'])
    for r in read('bounds.csv'):
        key=r['row']
        C=counts[key]
        T=int(r['T'])
        N=int(r['N'])
        X=[N*Q(rows[key][k])-5*c for k,c in zip(('D','DnoM','DnoL'),C)]
        U=min(capacity(C,X,T-5))
        k,n,x=sharp(C,X,T-5)
        max_accounts=min(N,k//2)
        gap=int(r['split_upper'])-max_accounts
        assert int(r['attained'])<=max_accounts<=int(r['split_upper']) and U-4<=k<=U
        tally[T,'records',int(U)-k]+=1
        tally[T,'accounts',gap]+=1
        w.writerow([key,T,k,max_accounts,n,x,gap])
for (T,unit,gap),v in sorted(tally.items()): print(T,unit,gap,v)
