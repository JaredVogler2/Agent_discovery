"""Registered deterministic comparisons using archived BLS levels."""
import csv,calendar
from collections import defaultdict
from model import critical,feasible,cost
panel=defaultdict(list)
names={}
with open('inputs/panel.csv') as f:
    for row in csv.DictReader(f):
        c=row['code']
        names[c]=row['industry']
        assert not row['stock_flag'] and not row['hires_flag']
        panel[c].append((row['month'],int(row['stock']),int(row['hires'])))
assert len(panel)==20
def weekend(m):
    y,j=map(int,m.split('-'))
    first,n=calendar.monthrange(y,j)
    return (first+n-1)%7>=5

def save(name,rows):
    with open(name+'.csv','w') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

grid=[]
summary=[]
for start,end in [(2016,2025),(2016,2020),(2021,2025)]:
    for code,rows in panel.items():
        assert len(rows)==121
        m,v,hi=zip(*(r for r in rows if f'{start-1}-12'<=r[0]<=f'{end}-12'))
        h=hi[1:]
        assert len(h)==12*(end-start+1)
        tag=dict(start=start,end=end,code=code,hires=sum(h))
        for mode,late in [('left',[0]*len(hi)),('wk10',[10*weekend(i) for i in m]),
                           ('wk100',[100*weekend(i) for i in m]),('both',[100]*len(hi))]:
            b=[a*p//100 for a,p in zip(hi,late)]
            flags={f'feasible_{n}':int(feasible(h,v,b,[a*n//100 for a in v[:-1]]))
                   for n in (0,10,25,100)}
            assert flags['feasible_100']
            base=cost(h,v,b,[0]*len(h))
            for u in [0,10,25,50,100]:
                unmatched=[a*u//100 for a in h]
                separate=sum(max(0,a-z-v[i]-min(v[i+1],b[i+1]))
                             for i,(a,z) in enumerate(zip(h,unmatched)))
                joint=cost(h,v,b,unmatched)
                assert joint>=separate and (mode!='left' or joint==separate)
                assert u!=100 or joint==0
                grid.append(dict(**tag,mode=mode,unmatched_pct=u,individual=separate,joint=joint,
                                 total_only10=max(0,base-sum(h)//10),**flags))
                if u==10 and mode=='left':
                    left=joint
                if u==10 and mode=='both':
                    assert joint<=left
                    num,den,i,j=critical(h,v)
                    out=dict(**tag,individual=separate,joint=joint,left=left,
                             total_only10=max(0,base-sum(h)//10),
                             critical_num=num,critical_den=den,
                             first=m[i+1] if i is not None else '',last=m[j+1] if j is not None else '')
                    prior=joint/sum(h)
                    for e in (0,5,10):
                        low=[max(0,a*(100-e)//100-500) for a in h]
                        high=[a*(100+e)//100+500 for a in v]
                        latehi=[a*(100+e)//100+500 for a in hi]
                        hidden=cost(low,high,latehi,[a//10 for a in low])
                        denom=sum(latehi[1:])
                        out[f'stress{e}']=hidden
                        out[f'denom{e}']=denom
                        assert hidden/denom<=prior
                        prior=hidden/denom
                    summary.append(out)
    block=[r for r in summary if r['start']==start and r['end']==end and r['code']!='000000']
    print(start,end,'leaves',len(block),'gain>=5pp',sum(20*(r['joint']-r['individual'])>=r['hires'] for r in block),
          'stress>=5%',sum(20*r['stress10']>=r['denom10'] for r in block))
    if start==2016 and end==2025:
        for r in summary:
            print(r['code'],*(round(100*r[k]/r['hires'],3) for k in ['individual','joint','left','total_only10']),
                  round(100*r['critical_num']/r['critical_den'],3),round(100*r['stress10']/r['denom10'],3))
        for mode in ('left','wk10','wk100','both'):
            cand=[r for r in grid if r['mode']==mode and r['code']!='000000']
            print(mode,'feasible counts W=0,10,25,100',
                  [sum(r['feasible_'+str(w)] for r in cand if r['unmatched_pct']==10) for w in (0,10,25,100)],
                  'sum joint u=0,10,25,50,100',
                  [sum(r['joint'] for r in cand if r['unmatched_pct']==u) for u in (0,10,25,50,100)])
save('summary',summary)
save('grid',grid)
