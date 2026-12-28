"""Post-development robust rule applied to prespecified S scenarios."""
import csv
from robust import radius,solve,matrices,names,np
from collections import Counter
from itertools import product

with open('test_lags.csv') as f:
    rows=[r for r in csv.reader(f) if r[3]=='S']
with open('test.csv') as f:
    base={(r['day'],r['hour'],r['perturb'],r['decoder'],r['injection']):r
          for r in csv.DictReader(f) if r['score']=='S'}
Y=np.array([r[5:] for r in rows],float)
with open('trim.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('day hour perturb decoder k injection call residual qualified'.split())
    for k,plane in product(range(3),[False,True]):
        dec='Plane' if plane else 'Raw'
        rho=radius(k,plane,False)
        counts=Counter()
        for r,(j,z) in zip(rows,solve(Y,matrices(k,plane)),strict=True):
            day,hour,p,_,c=r[:5]
            ok=int(names[j]==c)
            qualifies=int(z<rho)
            if k==0:
                ref=base[day,hour,p,dec,c]
                assert ref['call']==names[j] and int(ref['qualified'])==qualifies
                assert abs(float(ref['norm'])-z)<1e-8
            w.writerow([day,hour,p,dec,k,c,names[j],format(z,'.10f'),qualifies])
            counts[p,'total']+=1
            counts[p,'qualified']+=qualifies
            counts[p,'correct']+=qualifies*ok
            counts[p,'hits']+=int(c!='none')*ok
            counts[p,'injected']+=int(c!='none')
            counts[p,'false']+=int(c=='none')*(1-ok)
        for p in ('base','mix','filter','lon','lat'):
            print(k,dec,p,*[counts[p,v] for v in 'hits injected false correct qualified total'.split()])
