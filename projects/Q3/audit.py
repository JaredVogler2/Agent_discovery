"""Exact regional order-weighting calculations."""
import csv,json
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product

def save(name,header,rows):
    with open(name+'.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)

def optimize(c):
    sizes=sorted({1,*c})
    value=c.get(sizes[-1],0)
    ratios=[]
    for n,m in reversed(list(zip(sizes,sizes[1:]))):
        ratio=F(n,m) if value>0 else F(1)
        ratios.append(ratio)
        value=c.get(n,0)+ratio*value
    weights={1:F(1)}
    for n,m,q in zip(sizes,sizes[1:],reversed(ratios)):
        weights[m]=weights[n]*q
        assert weights[n]>=weights[m] and n*weights[n]<=m*weights[m]
    assert sum(c[n]*weights[n] for n in c)==value
    return value,weights

def check():
    count=0
    for d in product(range(-2,3),repeat=4):
        sizes=[1,2,4,7]
        c=dict(zip(sizes,d))
        values=[]
        for flags in product([0,1],repeat=3):
            weights=[F(1)]
            for a,b,r in zip(sizes,sizes[1:],flags):weights.append(weights[-1]*(F(a,b) if r else 1))
            values.append(sum(k*w for k,w in zip(d,weights)))
        assert min(values)==optimize(c)[0]
        count+=1
    print('synthetic',count)

ORDERS='SOV SVO VSO VOS OVS OSV'.split()
NONE='No dominant order'
def top(scores):return sorted(x for x,y in scores.items() if y==max(scores.values()))
def js(obj):return json.dumps(obj,sort_keys=True,ensure_ascii=False,default=str)

def analyze(data):
    regions=[]
    margins=[]
    weights=[]
    for group in ('family','seventh','genus','matched','root'):
        orders=ORDERS+([NONE] if group=='seventh' else [])
        for area in sorted({r['area'] for r in data}):
            rows=[r for r in data if r['area']==area and r['order'] in orders and (r['root'] or group not in ('matched','root'))]
            cells=defaultdict(Counter)
            for r in rows:
                key=r['family']
                if group=='genus':key+=' / '+r['genus']
                if group=='root':key=r['root']
                cells[key][r['order']]+=1
            size={k:sum(v.values()) for k,v in cells.items()}
            totals=lambda w:{o:sum(w[k]*v[o] for k,v in cells.items()) for o in orders}
            raw=totals({k:1 for k in cells})
            family=totals({k:F(1,n) for k,n in size.items()})
            a,b=top(raw),top(family)
            start=[group,area,len(rows),len(cells),'|'.join(a),'|'.join(b)]
            if len(rows)<30 or len(cells)<3 or len(a)!=1:
                regions.append([*start,'','','','','','','',js(raw),js(family)])
                continue
            lead=a[0]
            breaks=[]
            strict=[]
            path=[]
            minima=[]
            for o in orders:
                if o==lead:continue
                diff={k:v[lead]-v[o] for k,v in cells.items()}
                m0=raw[lead]-raw[o]
                m1=family[lead]-family[o]
                if m1<=0:path.append((F(m0,m0-m1),o))
                gains=sorted(((d*(1-F(1,size[k])),k) for k,d in diff.items() if size[k]>1 and d>0),key=lambda z:(-z[0],z[1]))
                chosen=[]
                gap=m0
                tie=None
                win=None
                for gain,k in gains:
                    gap-=gain
                    chosen.append(k)
                    if gap<=0 and tie is None:
                        tie=len(chosen)
                        breaks.append((tie,o))
                    if gap<0 and win is None:
                        win=len(chosen)
                        new=totals({h:F(1,n) if h in chosen else 1 for h,n in size.items()})
                        assert new[lead]-new[o]==gap and lead not in top(new)
                        strict.append((win,o,list(chosen),top(new)))
                c=Counter()
                for k,d in diff.items():c[size[k]]+=d
                low,w=optimize(c)
                high=-optimize({n:-v for n,v in c.items()})[0]
                assert low<=min(m0,m1)<=max(m0,m1)<=high
                minima.append((low,o))
                if low<0:
                    new=totals({h:w[n] for h,n in size.items()})
                    assert lead not in top(new)
                    weights.append([group,area,lead,o,low,js(w),js(new)])
                margins.append([group,area,lead,o,m0,m1,tie,win,gap,low,high])
            rank=min(strict) if strict else ('','','','')
            out=[*start,min(breaks)[0] if breaks else '',rank[0],rank[1],js(rank[2]),js(rank[3]),
                 min(path)[0] if path else '',min(minima)[0],js(raw),js(family)]
            regions.append(out)
            print(*out[:13])
    save('regions','model area records groups initial endpoint break_count displace_count challenger switched new_leaders lambda_first min_size_margin initial_counts weighted_counts',regions)
    save('margins','model area initial rival start end break_count displace_count min_individual min_size max_size',margins)
    save('rules','model area initial rival min_size weights new_counts',weights)

if __name__=='__main__':
    check()
    with open('raw.csv') as f:data=list(csv.DictReader(f))
    analyze(data)
