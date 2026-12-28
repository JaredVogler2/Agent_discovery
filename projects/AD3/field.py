"""Test every directed pair eligible in the lower section."""
from terminal import pval,score,F
from itertools import permutations
import csv

def holm(records,key):
    running=F(0)
    ordered=sorted(records,key=lambda r:r[key])
    for i,r in enumerate(ordered):
        running=max(running,min(F(1),(len(records)-i)*r[key]))
        r[key+'_holm']=running

def analyze(mode,ids,raw):
    samples=[]
    groups={}
    for r in raw:
        if r['block']!='test':continue
        l,u=F(r['lo']),F(r['hi'])
        if mode=='midpoint':l=u=(l+u)/2
        taxa={i for i in ids if int(r[i])}
        if mode=='merge':groups.setdefault((l,u),set()).update(taxa)
        else:samples.append(((l,u),taxa))
    if mode=='merge':samples=list(groups.items())
    windows,found=zip(*samples)
    out=[]
    for a,b in permutations(ids,2):
        labels=[int(a in x)+2*int(b in x) for x in found]
        n,z,k,m=score(windows,labels)
        out.append(dict(mode=mode,A=a,B=b,discordant=n,B_only=z,T=k,m=m,
                        p_count=pval(n,z,k),p1=pval(n,z,m),p2=pval(n,z,m,2)))
    for key in ['p1','p2']:holm(out,key)
    alpha=F(1,20)
    print(mode,'columns',len(windows),'ordered pairs',len(out),'positive T',sum(r['T']>0 for r in out),
          'informative',sum(r['T']>0 and 0<r['B_only']<r['discordant'] for r in out))
    for key in ['p_count','p1','p2','p1_holm','p2_holm']:
        best=min(out,key=lambda r:r[key])
        print(key,'<=.05',sum(r[key]<=alpha for r in out),'minimum',best[key],'pair',best['A'],best['B'])
    print('nominal gains',sum(r['p1']<=alpha<r['p_count'] for r in out))
    return out

if __name__=='__main__':
    with open('windows.csv') as f:raw=list(csv.DictReader(f))
    ids=[i for i in raw[0] if i.isdigit() and any(int(r[i]) for r in raw if r['block']=='prior')]
    print('prior columns',sum(r['block']=='prior' for r in raw),'eligible',len(ids),ids)
    rows=[]
    for mode in ['main','merge','midpoint']:rows.extend(analyze(mode,ids,raw))
    with open('pairs.csv','w') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
