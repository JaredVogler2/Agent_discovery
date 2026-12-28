"""No numerical libraries. Check all positive certificates using exact integers."""
from collections import defaultdict,Counter
from datetime import date
import csv


def rows(name):
    with open(name+'.csv') as f:
        yield from csv.DictReader(f)


def check(raw,kind,obs):
    assert all(0<=q<=5 and m>=0 for q,i,h,m in raw)
    series={t:v for (s,t),v in obs.items() if s=='P'}
    if kind=='A':
        assert all(h in (0,1) for q,i,h,m in raw)
        total=sum(m for q,i,h,m in raw)
        weights=[sum(m for q,i,h,m in raw if q==j) for j in range(6)]
        for (stage,t),v in obs.items():
            got=sum(m for q,i,h,m in raw if (i if stage=='P' else i+q+h)<=t)
            assert got*100==v*total
    else:
        if kind=='B+':
            weights=[sum(m for q,i,h,m in raw if q==j) for j in range(6)]
            ps=series
            assert len(ps)==max(ps)-min(ps)+1
        else:
            assert kind=='B'
            tails={i:sum(m for q,j,h,m in raw if j==i) for i in {j for q,j,h,m in raw}}
            n=tails[max(tails)]
            weights=[sum(m for q,i,h,m in raw if q==j and i==max(tails)) for j in range(6)]
            assert len(tails)==max(tails)-min(tails)+1
            ps={}
            for i,val in tails.items():
                assert (100*val)%n==0
                ps[i]=100*val//n
                for j,w in enumerate(weights):
                    assert n*sum(m for q,t,h,m in raw if q==j and t==i)==w*val
            print('Adjusted P',sorted(ps.items()),'weights',weights)
        total=sum(weights)
        pp=[ps[t] for t in sorted(ps)]
        assert pp==sorted(pp) and min(pp)>=0 and max(pp)<=100
        def P(t):
            return ps.get(t,0 if t<min(ps) else 100)
        for (stage,t),v in obs.items():
            if stage=='P':
                assert abs(P(t)-v)<=2
            else:
                assert sum(w*P(t-q-1) for q,w in enumerate(weights))<=total*(v+2)
                assert sum(w*P(t-q) for q,w in enumerate(weights))>=total*(v-2)
    assert 0<total<=10**6 and total==sum(weights)
    return weights


cert=defaultdict(lambda:defaultdict(list))
for r in rows('integer'):
    cells=[int(r[k]) if r[k] else None for k in ('q','week','offset','units')]
    cert[r['state'],r['first'],r['second'],r['model']][r['year']].append(cells)
for state in ('Iowa','Illinois'):
    obs=defaultdict(dict)
    for row in rows(state):
        if row['current']:
            day=date.fromisoformat(row['sunday'])
            obs[str(day.year)][row['stage'],(day.timetuple().tm_yday-1)//7]=int(row['current'])
    for r in rows(state+'-scores'):
        if r['scenario']!='base':
            continue
        a,b=r['first'],r['second']
        for kind in ('A','B+','B'):
            needed=kind=='A' or (kind=='B+' and r['Bplus']=='1') or (kind=='B' and a=='2022' and b=='2023')
            if needed:
                records=cert[state,a,b,kind]
                assert set(records)=={a,b}
                assert check(records[a],kind,obs[a])==check(records[b],kind,obs[b])
print('Verified',Counter(k[3] for k in cert))
