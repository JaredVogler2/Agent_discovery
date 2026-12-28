"""Run only after blinding key release. Exact decimal decisions, pair-level bootstrap."""
from predict import D,apply,assess
import csv,sys
import numpy as np

def read(name):
    with open(name+'.csv') as f:return list(csv.DictReader(f))

def inject(row,channel,amplitude):
    out=row.copy()
    for j in (1,2,3):
        v=amplitude*(j==channel) if channel else amplitude/3
        for t in (3,4,5):
            k=f't{t}_{j}'
            out[k]=str(D(row[k])-v)
    return out

def check(key='key'):
    events={(r['pair'],r['kind']):r for r in read('events1')}
    lim={r['method']:D(r['threshold_x3']) for r in read('thresholds')}
    lookup={}
    challenge,predictions,keys=map(read,['challenge','predictions',key])
    assert len(challenge)==len(keys)==len(predictions)==2*len(events)
    for x,p,k in zip(challenge,predictions,keys):
        assert x['id']==p['id']==k['id']
        pair,kind,j=k['pair'],k['kind'],int(k['channel'])
        y=inject(events[pair,kind],j,D('.30'))
        assert all(D(v)==D(y[field]) for field,v in x.items() if field!='id')
        assert all(apply(x,m,l)==int(p[m]) for m,l in lim.items())
        idx=pair,kind,bool(j)
        assert idx not in lookup
        lookup[idx]=(j,p)
    return events,lim,lookup

def summarize():
    events,lim,keys=check(sys.argv[1] if len(sys.argv)>1 else 'key')
    n=len(events)//2
    sampling=np.random.default_rng(3751).integers(0,n,(5000,n))
    table=[]
    def metric(label,x,med=False):
        x=np.array(x,dtype=float)
        func=np.median if med else np.mean
        lo,hi=np.quantile(func(x[sampling],axis=1),[.025,.975])
        table.append([label,len(x),float(func(x)),float(lo),float(hi)])
    def rows(kind):return [events[str(i),kind] for i in range(1,n+1)]
    metric('solar_absolute_difference', [abs(int(a['solar_sum3'])-int(b['solar_sum3']))/3
             for a,b in zip(rows('rain'),rows('dry'))],True)
    for m,l in lim.items():
        for kind in ('rain','dry'):
            group=rows(kind)
            results=[]
            for r in group:
                idx=(r['pair'],kind)
                j,p=keys[idx+(True,)]
                _,c=keys[idx+(False,)]
                results.append([int(p[m])==j,int(p[m])==0,int(c[m])!=0])
            for label,values in zip(('correct','abstain','common_called'),zip(*results)):
                metric(f'{m}_{kind}_{label}',values)
            for year in ('2017','2018','2019','all'):
                a=[v for v,r in zip(results,group) if year=='all' or r['utc'].startswith(year)]
                print(m,kind,year,len(a),*np.array(a,dtype=int).sum(axis=0))
            for amp in map(D,('.15','.30','.60')):
                loc=[]
                false=[]
                for r in group:
                    vals=[apply(inject(r,j,amp),m,l) for j in range(4)]
                    loc.append(sum(vals[j]==j for j in range(1,4))/3)
                    false.append(vals[0]!=0)
                metric(f'{m}_{kind}_{amp}_all_channels',loc)
                metric(f'{m}_{kind}_{amp}_common',false)
    cold=[]
    warm=[]
    changes=[]
    for kind in ('rain','dry'):
        val=[assess(r) for r in rows(kind)]
        cold.append(np.array([v[0]>lim['change'] for v in val],dtype=int))
        warm.append(np.array([v[2]>lim['change'] for v in val],dtype=int))
        changes.append(np.array([float(v[3])/9 for v in val]))
        metric(kind+'_median_change',changes[-1],True)
        metric(kind+'_cold',cold[-1])
        metric(kind+'_warm',warm[-1])
    metric('paired_change_diff',changes[0]-changes[1],True)
    metric('paired_cold_diff',cold[0]-cold[1])
    metric('paired_warm_diff',warm[0]-warm[1])
    with open('statistics.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('metric n value lower upper'.split())
        w.writerows(table)

if __name__=='__main__':summarize()
