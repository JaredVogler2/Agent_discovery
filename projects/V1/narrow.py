"""Exploratory only. Re-tabulate known cases for one narrow positive interior width per target."""
from collections import Counter
import csv
with open('cases1.csv') as f:
    outcomes={(r['frame'],r['tree'],int(r['q'])):r for r in csv.DictReader(f)}
counts=Counter()
with open('widths1.csv') as f:
    for t,s,k,*w in list(csv.reader(f))[1:]:
        if (t,k,1) not in outcomes:continue
        widths=list(map(int,w))[15:46]
        if (t,k)==('1880','DG-012'):print(t,k,'q4 width',widths[4],'interior median',sorted(widths[1:-1])[14])
        pool=[(widths[q],q) for q in range(1,30) if widths[q]>0]
        if not pool:
            counts[t,'none']+=1
            continue
        _,q=min(pool)
        r=outcomes[t,k,q]
        counts[t,'eligible']+=1
        if r['ungapped'] in ('0','1','tie'):continue
        counts[t,'unrelated']+=1
        counts[t,'tree']+=int(r['tree_stable'])
        counts[t,'site']+=int(r['site_stable'])
        counts[t,'both']+=int(r['tree_stable']==r['site_stable']=='1')
print(sorted(counts.items()))
