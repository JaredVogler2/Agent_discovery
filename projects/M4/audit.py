"""Check exact decisions without rerunning searches for feasible codebooks."""
import json,csv
from itertools import combinations,product
from collections import Counter,defaultdict
from apply import read_ranges
import packing
from exact import confirm
from lattice import solve

def check_solution(cuts,ranges,edges,rule,d,q):
    assert len(cuts)==len(ranges)
    for endpoints,(lo,hi) in zip(cuts,ranges):
        assert endpoints[0]==lo and endpoints[-1]==hi+1
        assert len(endpoints)<=q+1 and sorted(set(endpoints))==endpoints
    for i,j in edges:
        for left,right in [(i,j),(j,i)]:
            for a,b in zip(cuts[left],cuts[left][1:]):
                for c,e in zip(cuts[right],cuts[right][1:]):
                    if b-1-c>=d:
                        assert e-1-a < (d if rule=='p' else 0)

def check_ladder(obj,ranges,edges,q,d):
    offset,clique=obj
    assert sorted(set(clique))==clique
    assert all(e in edges for e in combinations(clique,2))
    gaps=set()
    omitted=0
    for i in clique:
        lo,hi=ranges[i]
        points=list(range(lo+(offset-lo)%d,hi+1,d))
        omitted+=max(0,len(points)-q)
        gaps.update(points[1:])
    assert omitted>len(gaps)

def main():
    data=read_ranges()
    starts=list(csv.DictReader(open('ice.csv')))
    ends=list(csv.DictReader(open('optimal.csv')))
    assert len(ends)==len(starts)==480
    items=iter(map(json.loads,open('proofs.jsonl')))
    status={}
    stats=defaultdict(Counter)
    modes=Counter()
    for i,(r,o) in enumerate(zip(starts,ends)):
        assert int(o['index'])==i
        graph=r['graph']
        edges=list(combinations(range(4),2)) if graph=='complete' else [(0,1),(1,2),(2,3)]
        ranges=data[r['hemisphere'],int(r['month']),int(r['delta'])]
        d=int(r['d'])
        for kind in 'pc':
            result=int(r[kind+'_hi'])
            for b in range(int(r[kind+'_lo']),result):
                ix,k,bit,how,proof=next(items)
                assert (ix,k,bit)==(i,kind,b)
                args=ranges,edges,1<<b,d,kind
                modes[how]+=1
                status[i,kind,b]=(how=='sat')
                if how=='sat':
                    check_solution(proof,ranges,edges,kind,d,1<<b)
                    result=b
                    break
                elif how=='packing':
                    packing.verify(*args,proof)
                elif how=='ladder':
                    assert kind=='p'
                    check_ladder(proof,ranges,edges,1<<b,d)
                else:
                    assert how=='dual'
                    assert solve(ranges,edges,d,kind,1<<b) is None
                    if (i,kind,b)==(460,'p',4):
                        # Both endpoint solvers exhausted their initial time limit.
                        # Use the separate totalizer/Glucose check for this case.
                        assert solve(ranges,edges,d,kind,1<<b,True) is None
                    else:
                        verdict,z,c,_=confirm(*args)
                        assert verdict is False,(i,kind,b,z,c)
            assert int(o[kind+'_bits'])==result
        v=stats[graph,d]
        p,c,base=map(int,[o['p_bits'],o['c_bits'],r['private_bits']])
        v.update(n=1,private=base,p=p,c=c,p_gain=int(o['p_gain'])>0,c_gain=int(o['c_gain'])>0,
                 saves=p<base,p_less_c=p<c)
    assert next(items,None) is None
    print('proof modes',modes)
    for k,v in stats.items():print(*k,dict(v))
    print('all',sum(stats.values(),Counter()))
    attempts=Counter()
    for line in open('decisions.jsonl'):
        i,k,b,secs,z,c,code=json.loads(line)
        attempts[z,c]+=1
        for decision in (z,c):
            if decision in ('sat','unsat'):assert status[i,k,b]==(decision=='sat'),(i,k,b,z,c)
        if code:
            r=starts[i]
            edges=list(combinations(range(4),2)) if r['graph']=='complete' else [(0,1),(1,2),(2,3)]
            check_solution(code,data[r['hemisphere'],int(r['month']),int(r['delta'])],edges,k,int(r['d']),1<<b)
    print('earlier',attempts)

if __name__=='__main__':main()
