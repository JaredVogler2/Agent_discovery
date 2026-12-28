"""Independent comparator based on correlation of first differences."""
import csv
from collections import Counter
from decimal import Decimal,localcontext
import numpy as np
from align import windows

def centered_unit(x):
    d=np.diff(x)
    y=d-d.mean(axis=-1,keepdims=True)
    norms=np.sqrt((y*y).sum(axis=-1,keepdims=True))
    if not norms.all():raise ValueError('zero variance')
    return y/norms

def evaluate(x,refs,sites):
    r=windows(refs,len(x),axis=1)[:,1:30]
    a=centered_unit(r)@centered_unit(x)
    score=a.sum(axis=0)
    best=score.argmax()
    cols=np.arange(29)!=best
    gaps=a[:,[best]]-a[:,cols]
    g=gaps.sum(axis=0)
    minima=(g.min(),(g-gaps).min(),(g-sites@gaps).min())
    return ('tie' if minima[0]<=1e-9 else str(best-14)),bool(min(minima)>1e-9),float(min(minima))

def confirm(x,refs,sites,offset):
    # Re-evaluate normalized dot products from integer sufficient statistics.
    d=np.diff(x)
    r=np.diff(windows(refs,len(x),axis=1)[:,1:30],axis=2)
    n=len(d)
    num=n*(r@d)-r.sum(axis=2)*d.sum()
    norms=n*(r*r).sum(axis=2)-r.sum(axis=2)**2
    aa=int(n*(d@d)-d.sum()**2)
    with localcontext() as ctx:
        ctx.prec=50
        def calc(i,j):return Decimal(int(num[i,j]))/Decimal(aa*int(norms[i,j])).sqrt()
        j=14+offset
        vals=[calc(i,j) for i in range(len(refs))]
        bound=Decimal('Infinity')
        for k in range(29):
            if k==j:continue
            gaps=[v-calc(i,k) for i,v in enumerate(vals)]
            bound=min(bound,sum(gaps)-max([0,*gaps]+[sum(g for g,v in zip(gaps,grp) if v) for grp in sites]))
        assert bound>Decimal('1e-9')
        return float(bound)

def main():
    with open('widths1.csv') as f:raw=list(csv.reader(f))[1:]
    with open('cases1.csv') as f:cases=list(csv.DictReader(f))
    extra=[]
    counts=Counter()
    for t,s,k,*x in raw:
        selected=[r for r in cases if r['frame']==t and r['tree']==k and r['site']==s]
        if not selected:continue
        refs=[r for r in raw if r[0]==t and r[1]!=s]
        M=np.array([r[3:] for r in refs],dtype=np.int64)
        group=np.array([[int(r[1]==site) for r in refs] for site in sorted(set(r[1] for r in refs))])
        target=np.array(x,dtype=np.int64)[15:46]
        n=len(M)
        for row in selected:
            q=int(row['q'])
            false=row['ungapped'] not in ('0','1','tie')
            robust=false and row['site_stable']==row['tree_stable']=='1'
            half=robust and int(row['radius'])>n//2
            counts[t,'half']+=int(half)
            xcut=np.delete(target,q)
            try:
                full=evaluate(target,M,group)
                short=evaluate(target[:-1],M,group)
                gap=evaluate(xcut,M,group)
            except ValueError:
                counts[t,'undefined']+=1
                extra.append([t,k,q,n,int(half),'undefined','','','','','','',''])
                continue
            control=full[:2]==short[:2]==('0',True)
            same=row['ungapped']==gap[0] and gap[0]!='tie'
            qualifies=robust and control and same and gap[1]
            lower=''
            if qualifies:
                lower=min(confirm(target,M,group,0),confirm(target[:-1],M,group,0),
                          confirm(xcut,M,group,int(gap[0])))
            counts[t,'same' if same else 'tie' if 'tie' in (row['ungapped'],gap[0]) else 'different']+=1
            counts[t,'match']+=int(qualifies)
            counts[t,'controls']+=int(control)
            extra.append([t,k,q,n,int(half),full[0],short[0],int(control),gap[0],int(gap[1]),int(same),int(qualifies),lower])
    with open('pearson.csv','w') as f:
        csv.writer(f,lineterminator='\n').writerows(['frame tree q n half full short control offset stable same match checked_min'.split()]+extra)
    print(sorted(counts.items()))
    for t in sorted(set(r[0] for r in raw)):
        def rank(item):
            row,r=item
            return int(row['radius'])/r[3] if row['ungapped'] not in ('0','1','tie') else 0
        print('max fraction',t,max(rank(item) for item in zip(cases,extra) if item[1][0]==t))
    assert all((r['frame'],r['tree'],int(r['q']))==tuple(v[:3]) for r,v in zip(cases,extra))
if __name__=='__main__':main()
