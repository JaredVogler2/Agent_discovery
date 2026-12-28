"""Direct symbol tables, clique search and arithmetic application."""
from collections import Counter,defaultdict
from itertools import combinations,product
from pathlib import Path
import csv
from functools import lru_cache

@lru_cache(None)
def parts(n):
    if n==1:
        return [(0,)]
    return [p+(i,) for p in parts(n-1) for i in range(max(p)+2)]

def valid(a,b,d,cert,offset=0):
    masks=defaultdict(int)
    for x,i in enumerate(a):
        for y,j in enumerate(b):
            z=x-y+offset
            masks[i,j] |= (1 if z>=d else 2 if z<=-d else 4 if z>0 else 8 if z<0 else 16)
    if cert:
        return all(not((v&1 and v&26) or (v&2 and v&21)) for v in masks.values())
    return all(v&3!=3 for v in masks.values())

def clique(adj,candidates,k):
    if not k:
        return True
    while candidates:
        bit=candidates&-candidates
        candidates ^= bit
        j=bit.bit_length()-1
        if adj[j]&bit:
            return True
        if clique(adj,candidates&adj[j],k-1):
            return True
    return False

def graph_sizes():
    E=list(combinations(range(4),2))
    counts=Counter()
    for choose in product((0,1),repeat=6):
        edges={e for e,z in zip(E,choose) if z}
        omega=max(k for k in range(1,5) if any(
            set(combinations(v,2))<=edges for v in combinations(range(4),k)))
        chi=min(k for k in range(1,5) if any(all(c[i]!=c[j] for i,j in edges)
                 for c in product(range(k),repeat=4)))
        assert chi==omega
        counts[chi]+=1
    return counts

def checks():
    sizes=graph_sizes()
    comparisons=0
    for n in range(1,7):
        labels=parts(n)
        for d,cert in product(range(1,n+1),(False,True)):
            B=(n+d-1)//d
            adj=[sum(1<<i for i,b in enumerate(labels) if valid(a,b,d,cert)) for a in labels]
            for q in range(1,n+1):
                allparts=sum(1<<i for i,a in enumerate(labels) if max(a)<q)
                contiguous=sum(1<<i for i,a in enumerate(labels) if max(a)<q and list(a)==sorted(a))
                merged=[v for v in product((0,1),repeat=B-1)
                        if sum(v)>=B-q and not any(x and y for x,y in zip(v,v[1:]))]
                masks=[sum(1<<i for i,x in enumerate(v) if x) for v in merged]
                adjacency=[sum(1<<j for j,b in enumerate(masks) if a&b==0) for a in masks]
                for k,num in sizes.items():
                    expected=q>=(1 if k==1 else B if cert else B-(B-1)//k)
                    for which in (allparts,contiguous):
                        assert clique(adj,which,k)==expected
                    if not cert and k>1:
                        assert clique(adjacency,(1<<len(masks))-1,k)==expected
                    comparisons+=num
    print('shared',comparisons,sizes)
    choices=list(combinations(range(6),2))
    count=0
    for (l,r),(s,t) in product(choices,repeat=2):
        for d,cert in product(range(1,6),(False,True)):
            solutions=[(1+max(max(a),max(b)),list(a)==sorted(a) and list(b)==sorted(b))
                       for a,b in product(parts(r-l),parts(t-s)) if valid(a,b,d,cert,l-s)]
            assert min(solutions)[0]==min(q for q,contig in solutions if contig)
            count+=1
    print('unequal',count)

def check_codes(ranges,edges,cuts,d,cert):
    def intervals(v):
        return list(zip(cuts[v], [u-1 for u in cuts[v][1:]]+[ranges[v][1]]))
    for i,j in edges:
        for (l,r),(s,t) in product(intervals(i),intervals(j)):
            low,high=l-t,r-s
            if low<=-d and high>=(0 if cert else d) or high>=d and low<=(0 if cert else -d):
                return False
    return True

def application():
    groups=defaultdict(dict)
    with (Path(__file__).resolve().parents[1]/'K2'/'levels.csv').open() as fp:
        for r in csv.DictReader(fp):
            if r['unit']=='km2':
                lo=int(r['L'])
                groups[r['hemisphere'],r['month'],r['delta']][int(r['year'])]=(lo,lo+int(r['B']))
    for complete in (False,True):
        edges=list(combinations(range(4),2)) if complete else [(0,1),(1,2),(2,3)]
        k=4 if complete else 2
        report=Counter()
        for years,d in product(groups.values(),(50000,100000,250000)):
            ranges=[years[y] for y in range(2006,2010)]
            base=min(x for x,y in ranges)
            private=[list(range(x,y+1,d)) for x,y in ranges]
            assert check_codes(ranges,edges,private,d,False)
            private_ok=check_codes(ranges,edges,private,d,True)
            def bins(s):
                return [[x]+[p for p in range(base+d,y+1,d) if p>x and (p-base)//d%k!=(v+s)%k]
                        for v,(x,y) in enumerate(ranges)]
            common=[[x]+[p for p in range(base+d,y+1,d) if p>x] for x,y in ranges]
            assert check_codes(ranges,edges,common,d,True)
            width=lambda b:max(map(len,b))
            options=[private]+[bins(s) for s in range(k)]
            for opt in options:
                assert check_codes(ranges,edges,opt,d,False)
            lower=1
            for c in range(2,k+1):
                for clique_set in combinations(range(4),c):
                    if not set(combinations(clique_set,2))<=set(edges):
                        continue
                    a=max(ranges[i][0] for i in clique_set)
                    b=min(ranges[i][1] for i in clique_set)
                    if b>=a:
                        lower=max(lower,1+(b-a)//d-((b-a)//d)//c)
            upper=min(map(width,options))
            assert lower<=upper
            bits=lambda n:(n-1).bit_length()
            report.update(dict(n=1,private_cert=int(private_ok),tight_q=int(lower==upper),
                tight_b=int(bits(lower)==bits(upper)),save_b=int(bits(width(private))>bits(upper)),
                save_q=int(width(private)>upper),sum_bits=bits(upper),sum_private=bits(width(private)),
                sum_lower=bits(lower),sum_common=bits(width(common))))
        print('complete',complete,report)

if __name__=='__main__':
    checks()
    application()
