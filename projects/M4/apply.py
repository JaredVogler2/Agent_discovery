"""Public ranges only. No measured marginal counts enter design or evaluation."""
from collections import defaultdict,Counter
from itertools import combinations,product
from pathlib import Path
import csv

def read_ranges():
    out=defaultdict(dict)
    with (Path(__file__).resolve().parent.parent/'K2'/'levels.csv').open() as f:
        for row in csv.DictReader(f):
            if row['unit']!='km2':continue
            key=row['hemisphere'],int(row['month']),int(row['delta'])
            low=int(row['L'])
            out[key][int(row['year'])]=(low,low+int(row['B']))
    assert len(out)==80
    return {k:[values[y] for y in range(2006,2010)] for k,values in sorted(out.items())}

def bins(interval,origin,d,period=1,skip=None):
    lo,hi=interval
    ends=[]
    for z in range((lo-origin)//d+1,(hi-origin)//d+1):
        if z%period!=skip:ends.append(origin+z*d-1)
    ends.append(hi)
    starts=[lo]+[x+1 for x in ends[:-1]]
    assert all(a<=b for a,b in zip(starts,ends))
    return list(zip(starts,ends))

def verify(books,edges,d):
    certificate=True
    for i,j in edges:
        for (a,b),(c,e) in product(books[i],books[j]):
            assert not (e-a>=d and b-c>=d)
            if (e-a>=d and b>=c) or (b-c>=d and e>=a):certificate=False
    return certificate

def size(books):
    return max(map(len,books))
def bits(q):
    return (q-1).bit_length()

def evaluate(domains,graph,d):
    complete=list(combinations(range(4),2))
    path=[(0,1),(1,2),(2,3)]
    edges=path if graph=='path' else complete
    period=2 if graph=='path' else 4
    origin=min(a for a,b in domains)
    baseline=[bins(v,v[0],d) for v in domains]
    base_cert=verify(baseline,edges,d)
    unmerged=[bins(v,origin,d) for v in domains]
    assert verify(unmerged,edges,d)
    variants=[]
    for shift in range(period):
        books=[bins(v,origin,d,period,(i+shift)%period) for i,v in enumerate(domains)]
        verify(books,edges,d)
        variants.append((size(books),shift))
    promise,shift=min(variants+[(size(baseline),-1)])
    cert=size(unmerged)
    lb_p=lb_c=1
    for k in range(2,5):
        for clique in combinations(range(4),k):
            if any(edge not in edges for edge in combinations(clique,2)):continue
            n=min(domains[i][1] for i in clique)-max(domains[i][0] for i in clique)+1
            if n>0:
                B=(n+d-1)//d
                lb_p=max(lb_p,B-(B-1)//k)
                lb_c=max(lb_c,B)
    assert lb_p<=promise<=cert and lb_c<=cert
    return dict(graph=graph,d=d,base_cert=int(base_cert),shift=shift,private=size(baseline),
                p_lower=lb_p,p_upper=promise,c_lower=lb_c,c_upper=cert,
                private_bits=bits(size(baseline)),p_lo=bits(lb_p),p_hi=bits(promise),
                c_lo=bits(lb_c),c_hi=bits(cert))

def main():
    ranges=read_ranges()
    results=[]
    counts=defaultdict(Counter)
    for key,domains in ranges.items():
        for graph,d in product(['path','complete'],[50000,100000,250000]):
            r=evaluate(domains,graph,d)
            results.append(dict(hemisphere=key[0],month=key[1],delta=key[2],**r))
            counts[graph,d].update(n=1,p_tight=r['p_lo']==r['p_hi'],c_tight=r['c_lo']==r['c_hi'],
                                   save=r['p_hi']<r['private_bits'],base_cert=r['base_cert'],
                                   proven_p_vs_c=r['p_hi']<r['c_lo'])
    with open('ice.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=results[0],lineterminator='\n')
        w.writeheader()
        w.writerows(results)
    for k,v in counts.items():print(*k,dict(v))
if __name__=='__main__':main()
