"""Exact sweep over flow tolerance, conditional on fixed recorded panels."""
from analyze import UNITS,panel,csv,solve,Q,pattern,write,status
from itertools import combinations,pairwise
from collections import defaultdict


def verify_cycle(x,edges,v,total=None):
    if not edges:
        assert v==0
        return
    assert all(a[1]==b[0] for a,b in zip(edges,edges[1:]+edges[:1]))
    gain=order_time=delay=0
    for i,j,flag in edges:
        d=abs(x[i].t-x[j].t)
        if flag:
            assert x[j].b<=x[i].a
            gain+=x[j].L-x[i].U
            order_time+=d
        else:
            assert abs(i-j)==1
            delay+=d
    if total is None:assert delay>0 and gain==delay*v
    else:assert order_time>delay and gain==delay*(total-v)+order_time*v


def evaluate(base,e):
    q=[(p.a+p.b)/2 for p in base]
    x=[p._replace(a=u*(1-e),b=u*(1+e)) for p,u in zip(base,q)]
    F,C,R,pair,cc,rc=solve(x)[:6]
    lower=Q(0)
    for i,j in combinations(range(len(q)),2):
        if abs(q[i]-q[j])>=e*(q[i]+q[j]):
            for u,v in [(i,j),(j,i)]:
                if q[u]<=q[v]:
                    lower=max(lower,Q(x[u].L-x[v].U,x[j].t-x[i].t))
    assert lower==F
    verify_cycle(x,cc,C)
    verify_cycle(x,rc,R,F)
    return [F*UNITS,C*UNITS,R*UNITS,' '.join(map(str,pair)) if F else '',pattern(cc),pattern(rc)]


def main():
    base=defaultdict(list)
    for row in csv.DictReader(open('observations.csv')):
        if 3<=int(row['time'][5:7])<=8:
            base[row['site'],row['time'][:4]].append(row)
    sweeps=[]
    summary=[]
    for row in csv.DictReader(open('windows.csv')):
        s,y=row['site'],row['year']
        if row['scenario']!='main' or row['status']!='eligible':continue
        if row['group']!='primary' and (s,y)!=('06610000','2010'):continue
        x,m=panel(base[s,y],'main')
        assert len(x)==int(row['n']) and status(x,m)[0]=='eligible'
        q=[Q(v['flow']) for v in m]
        limit=Q(1,10)
        switches={abs(a-b)/(a+b) for a,b in combinations(q,2)}
        levels=sorted({e for e in switches if e<=limit}|{Q(0),limit,Q(1,20)})
        print(s,y,len(levels),flush=True)
        prev=None
        intervals=[]
        for v,e in enumerate(levels):
            a=evaluate(x,e)
            if e==Q(1,20):
                assert a[:3]==[Q(row[k]) for k in ['F','C','R']]
            if v:
                left=levels[v-1]
                b=evaluate(x,(left+e)/2)
                assert a[:3]==b[:3]
                assert a[0]<=prev[0] and a[1]<=prev[1]
                sweeps.append([s,y,'open',left,e,*b])
                intervals.append((left,e,b[0],b[1]))
            sweeps.append([s,y,'point',e,e,*a])
            prev=a
        single=sweeps[-(2*len(levels)-1)]
        intervals.insert(0,(Q(0),Q(0),single[5],single[6]))
        above=[e for l,e,f,c in intervals if f>Q(1,100)]
        bands=[]
        for l,e,f,c in intervals:
            if c<=f:continue
            if bands and l==bands[-1][1]:bands[-1][1]=e
            else:bands.append([l,e])
        txt=' '.join(('[' if l==0 and single[6]>single[5] else '(')+str(l)+','+str(e)+']' for l,e in bands)
        summary.append([s,y,row['group'],len(levels),max(above) if above else 'none',txt])
        if (s,y) in [('07289000','2011'),('06610000','2010')]:
            k=Q(97,1903) if s=='07289000' else Q(4800,84600)
            print('local switch',k,[(l,e,float(f),float(c)) for l,e,f,c in intervals if k in [l,e]],flush=True)
    write('sweep.csv','site year kind left right F C R pair cycle_C cycle_R',sweeps)
    write('bands.csv','site year group levels last_above separation',summary)
    print('rows',len(sweeps),'windows',len(summary))


if __name__=='__main__':main()
