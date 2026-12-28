"""Finite endpoint encoding of the two exact sign problems."""
from bisect import bisect_right
from itertools import combinations,product
from collections import Counter
import csv,json
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from apply import read_ranges,verify
from packing import pack,ladder

def formula(domains,edges,d,kind,q,encoding):
    residues=sorted({x%d for lo,hi in domains for x in (lo,hi+1)})
    cuts=[]
    variables=[]
    top=0
    for lo,hi in domains:
        coords=sorted(x for a in residues for x in range(lo+((a-lo)%d),hi+1,d))
        assert coords[0]==lo
        cuts.append(coords)
        variables.append([0]+list(range(top+1,top+len(coords))))
        top+=len(coords)-1
    clauses=[]
    for i,j in edges:
        A,B=cuts[i],cuts[j]
        for r,u in ([(d,d)] if kind=='p' else [(d,0),(0,d)]):
            for a,s in enumerate(A):
                if s+u>domains[j][1]:break
                # Outside this range one arm of the clause is empty.
                # Only the closest t on each side is necessary by inclusion.
                lower=max(0,bisect_right(B,s-r)-1)
                upper=min(len(B),bisect_right(B,s+u-1)+1)
                for b in range(lower,upper):
                    t=B[b]
                    if t+r>domains[i][1]:break
                    clauses.append(variables[i][a+1:bisect_right(A,t+r)]+
                                   variables[j][b+1:bisect_right(B,s+u)])
    for v in variables:
        if len(v)>q:
            cap=CardEnc.atmost(lits=v[1:],bound=q-1,top_id=top,encoding=encoding)
            clauses.extend(cap.clauses)
            top=max(top,cap.nv)
    return clauses,variables,cuts

def solve(domains,edges,d,kind,q,alternate=False):
    code=EncType.seqcounter if not alternate else EncType.totalizer
    cnf,var,cuts=formula(domains,edges,d,kind,q,code)
    name='cadical195' if not alternate else 'glucose42'
    with Solver(name=name,bootstrap_with=cnf) as s:
        if not s.solve():return None
        yes=set(s.get_model() or [])
    book=[]
    for a,v,(_,hi) in zip(cuts,var,domains):
        line=[a[0]]+[c for c,x in zip(a[1:],v[1:]) if x in yes]+[hi+1]
        assert len(line)<=q+1
        book.append(line)
    cert=verify([[(a,b-1) for a,b in zip(row,row[1:])] for row in book],edges,d)
    assert cert or kind=='p'
    return book

def check(domains,edges,d,kind,q):
    proof=solve(domains,edges,d,kind,q)
    if proof:return 'sat',proof
    args=domains,edges,q,d,kind
    separate=pack(*args)
    if separate:return 'packing',separate
    if kind=='p':
        obstruction=ladder(*args[:-1])
        if obstruction:return 'ladder',obstruction
    assert solve(domains,edges,d,kind,q,True) is None
    return 'dual',None

def tiny():
    stats=Counter()
    for row in csv.DictReader(open('unequal.csv')):
        a,b,c,e,d,p,t=map(int,row.values())
        for rule,best in [('p',p),('c',t)]:
            for q in range(max(1,best-1),best+1):
                mode,_=check([(a,b),(c,e)],[(0,1)],d,rule,q)
                assert (q==best)==(mode=='sat'),(row,rule,q,mode)
                stats[mode]+=1
    print('small',stats,flush=True)

def panels():
    ranges=read_ranges()
    stats=Counter()
    with open('proofs.jsonl','w') as log,open('optimal.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('index graph d p_bits c_bits p_gain c_gain private_saved'.split())
        for i,row in enumerate(csv.DictReader(open('ice.csv'))):
            domains=ranges[row['hemisphere'],int(row['month']),int(row['delta'])]
            graph=row['graph']
            edges=list(combinations(range(4),2)) if graph=='complete' else [(0,1),(1,2),(2,3)]
            costs={}
            for rule in 'pc':
                costs[rule]=int(row[rule+'_hi'])
                for b in range(int(row[rule+'_lo']),costs[rule]):
                    # On the panel, try direct lower-bound certificates first.
                    d=int(row['d'])
                    short=pack(domains,edges,2**b,d,rule)
                    steps=ladder(domains,edges,2**b,d) if rule=='p' else None
                    if short:mode,proof='packing',short
                    elif steps:mode,proof='ladder',steps
                    else:mode,proof=check(domains,edges,d,rule,2**b)
                    log.write(json.dumps([i,rule,b,mode,proof],separators=(',',':'))+'\n')
                    log.flush()
                    stats[mode]+=1
                    if mode=='sat':
                        costs[rule]=b
                        break
            p,c=costs['p'],costs['c']
            assert p<=c
            out.writerow([i,graph,row['d'],p,c,int(row['p_hi'])-p,int(row['c_hi'])-c,int(row['private_bits'])-p])
    print('panels',stats)

if __name__=='__main__':
    tiny()
    panels()
