"""Direct omission checks by reference correlations, retaining repeated targets."""
import csv,sys
from collections import defaultdict,Counter
import numpy as np
data=defaultdict(list)
with open('widths'+sys.argv[1]+'.csv') as f:
    for year,site,tree,*r in list(csv.reader(f))[1:]:
        data[year].append((site,tree,list(map(int,r))))
for year,records in sorted(data.items()):
    counts=Counter()
    sites=np.array([r[0] for r in records])
    print(year,len(records),sorted(Counter(sites.tolist()).items()))
    signs=np.sign(np.diff(np.array([r[2] for r in records]),axis=1))
    for s,name,w in records:
        refs=signs[sites!=s]
        ids=sites[sites!=s]
        def winner(sample):
            z=np.sign(np.diff(sample))
            scores=np.array([refs[:,t:t+len(z)]@z for t in range(1,30)])
            total=scores.sum(1)
            h=total.argmax()
            mask=np.arange(29)!=h
            if total[h]<=max(total[mask]):return None,False,False
            advantage=(scores[h]-scores[mask])
            margin=advantage.sum(1)
            return h-14,bool(np.all(margin>advantage.max(1))),all(np.all(margin>advantage[:,ids==k].sum(1)) for k in set(ids))
        u=w[15:46]
        if winner(u)!= (0,True,True) or winner(u[:-1])!=(0,True,True):continue
        counts['targets']+=1

        for j in range(1,30):
            offset,t,r=winner(u[:j]+u[j+1:])
            if offset in (None,0,1):continue
            counts['false']+=1
            counts['tree']+=t
            counts['site']+=r
            counts['both']+=t and r
    print(sorted(counts.items()))
