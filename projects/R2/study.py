"""Annual analysis using exact rational arithmetic. Durations measured in minutes."""
import csv
from math import floor,ceil
from statistics import median
from collections import Counter
from ledger import groups,capacity,Q,verify

nodes=('','noM','noL')
half=Q(1,2000)
def lower(x,b):
    return max(Q(0),x-b)

def ratio_ok(d,f,a):
    return (f+half>0 and lower(d,half)<= (a+half)*(f+half)
            and lower(a,half)*lower(f,half)<=d+half and a+half>=0 and d+half>=0)

def bounds(D,F,N,T,r):
    # Closed boxes. Bound the loss complement using total minus included.
    g=T-5
    def component(d,f,b):
        return min(f+b,max(Q(0),(d+b-5*lower(f,b))/g))
    pooled=min(lower(F[0],r),lower(D[0]-5*(F[0]+r),r)/g)
    up=min(component(D[j],F[j],r)+component(min(D[0]-D[j],D[0]-r),
        min(F[0]-F[j],F[0]-r),2*r) for j in (1,2))
    def people(v): return min(N,floor(v*N/2))
    return (people(lower(F[0],r))-people(up),people(pooled)-people(up))

def show(data):
    return ', '.join(f'{k}={v}' for k,v in sorted(data.items()))

with open('input.csv') as f: rows=list(csv.DictReader(f))
pairs=Counter((r['utility'],r['state']) for r in rows)
print('rows',len(rows),'unique utilities',len(set(r['utility'] for r in rows)),
      'unique ID-state',len(pairs),'repeated pairs',sum(x>1 for x in pairs.values()))
statuses=Counter()
eligible=[]
diagnostics=Counter()
with open('audit.csv','w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['row','status','ratio_tests','ratio_flags','C','CnoM','CnoL'])
    for row in rows:
        tests=flags=0
        for s in nodes:
            if all(row[k+s] for k in 'DFA'):
                tests+=1
                flags+=not ratio_ok(*(Q(row[k+s]) for k in 'DFA'))
        diagnostics.update(tests=tests,flags=flags,rows_tested=tests>0,rows_flagged=flags>0)
        N=Q(row['N'] or 0)
        C=['']*3
        if not all(row[k+s] for k in 'DF' for s in nodes) or N<=0 or N.denominator!=1:
            status='missing'
        else:
            N=int(N)
            D,F=([Q(row[k+s]) for s in nodes] for k in 'DF')
            C=[floor(f*N+Q(1,2)) for f in F]
            X=[d*N-5*c for c,d in zip(C,D)]
            if any(abs(Q(c,N)-f)>half for c,f in zip(C,F)): status='rounding'
            elif any(c<0 or x<0 or (c>0)!=(x>0) for a,b in zip(groups(C),groups(X))
                     for c,x in zip(a,b)): status='margins'
            elif any(c==1 for a in groups(C) for c in a): status='small'
            else:
                status='eligible'
                eligible.append((row['row'],N,D,F,C,X))
        w.writerow([row['row'],status,tests,flags,*C])
        statuses[status]+=1
print(show(statuses))
print('CAIDI',show(diagnostics))
print('C>N',sum(c[0]>N for r,N,d,f,c,x in eligible))
print('C>12N',sum(c[0]>12*N for r,N,d,f,c,x in eligible))
for key in ['ordinary','cap12']:
    shares=[Q(int(c[0]>N) if key=='ordinary' else max(0,ceil(Q(c[0]-N,11))),N)
            for r,N,d,f,c,x in eligible if c[0]<=12*N]
    print(key,'median pct',round(100*float(median(shares)),6),'max pct',round(100*float(max(shares)),6))
with open('bounds.csv','w') as out:
    w=csv.writer(out,lineterminator='\n')
    w.writerow(['row','T','N','ordinary_min','min_cap12','frequency_max','pooled_upper',
       'split_upper','attained','binding','gainF_0005','gainP_0005','gainF_005','gainP_005'])
    for T in (120,240,480,720):
        counts=Counter()
        gains=[[],[]]
        for row,N,D,F,C,X in eligible:
            med,los=capacity(C,X,T-5)
            U=min(med,los)
            kind='tie' if med==los else ('MED' if med<los else 'loss')
            counts[kind]+=1
            freq,pool,split,obtained=(min(N,floor(Q(v,2))) for v in
                    (C[0],min(C[0],X[0]/(T-5)),U,verify(C,X,T-5)))
            assert obtained<=split<=pool<=freq and split-obtained<=2
            counts['exact']+=obtained==split
            base=[freq-split,pool-split]
            tight=bounds(D,F,N,T,half)
            wide=bounds(D,F,N,T,10*half)
            for j,limit in enumerate((5,1)):
                assert wide[j]<=tight[j]<=base[j]
                gains[j].append(Q(100*base[j],N))
                for name,v in zip(('nom','tight','wide'),(base,tight,wide)):
                    counts[name+'FP'[j]]+=v[j]*100>=limit*N
            w.writerow([row,T,N,int(C[0]>N),max(0,ceil(Q(C[0]-N,11))) if C[0]<=12*N else '',
                        freq,pool,split,obtained,kind,*tight,*wide])
        print('T',T,show(counts),'median_pp',*[round(float(median(v)),6) for v in gains])
