"""Audit of H1 using individual boarding slots and passenger eligibility dates."""
from functools import cache
from itertools import product, combinations_with_replacement,groupby
from math import comb
from collections import Counter
import csv,gzip


@cache
def literal(ready,seats):
    # Recursive assignment of the next boarding slot to any available person.
    if not seats:
        assert not ready
        return 0
    values=[]
    for i,t in enumerate(ready):
        if t>seats[0]:
            break
        if i and t==ready[i-1]:
            continue
        rest=literal(ready[:i]+ready[i+1:],seats[1:])
        if rest is not None:
            values.append(rest+(t<seats[0]))
    return min(values,default=None)


@cache
def scores(ready,seats):
    free=literal(ready,seats)
    if any(t>s for t,s in zip(ready,seats)):
        assert free is None
        return None
    fifo=sum(t<s for t,s in zip(ready,seats))
    assert free is not None
    return free,fifo


def assignments(cohorts,shared):
    choices=[]
    for l,u,n in cohorts:
        if shared:
            choices.append([(x,)*n for x in range(l,u+1)])
        else:
            choices.append(combinations_with_replacement(range(l,u+1),n))
    return {tuple(sorted(sum(x,()))) for x in product(*choices)}


def minimum(options,seats):
    vals=[s for r in options if (s:=scores(r,seats)) is not None]
    return tuple(map(min,zip(*vals))) if vals else (None,None)


def local(d,groups):
    limits=[max([0]+[n-1 for l,u,n in groups if l<=j<u]) for j in range(1,d)]
    return max(sum(v*mask for v,mask in zip(limits,bits))
               for bits in product([0,1],repeat=d-1)
               if not any(a and b for a,b in zip(bits,bits[1:])))


def verify_grid():
    expected={(d,' '.join(f'{l}-{u}:{n}' for l,u,n in g))
              for d in (2,3,4)
              for r in (1,2,3)
              for g in combinations_with_replacement([(i,j,n) for i in range(1,d+1)
                  for j in range(i,d+1) for n in range(1,4)],r)
              if sum(n for l,u,n in g)<=6}
    stats=Counter()
    with gzip.open('raw.csv.gz','rt') as f:
        rows=csv.DictReader(f)
        for (d,label),batch in groupby(rows,key=lambda r:(int(r['d']),r['groups'])):
            expected.remove((d,label))
            G=[tuple(map(int,item.replace(':','-').split('-'))) for item in label.split()]
            n=sum(g[2] for g in G)
            M=max(g[2] for g in G)
            bound=local(d,G)
            opts=assignments(G,False),assignments(G,True)
            seen=set()
            for r in batch:
                B=tuple(map(int,r['B'].split()))
                assert len(B)==d and min(B)>=0 and sum(B)==n and B not in seen
                seen.add(B)
                stats['rows']+=1
                assert int(r['local'])==bound
                seats=tuple(i for i,b in enumerate(B,1) for _ in range(b))
                a,b,c,e=minimum(opts[0],seats)+minimum(opts[1],seats)
                assert (a,b,c,e)==tuple(int(r[k]) if r[k] else None for k in
                        ['individual_free','individual_fifo','shared_free','shared_fifo'])
                if a is None:
                    assert c is None
                    continue
                stats['feasible']+=1
                assert 0<=c-a<=bound<=d//2*(M-1)
                assert 0<=e-b<=(d-1)*(M-1)
                stats['free_gap']+=c>a
                stats['fifo_gap']+=e>b
                stats['priority_effect']+=e!=c
                stats['local_improvement']+=bound<d//2*(M-1)
            assert len(seen)==comb(n+d-1,d-1)
    assert not expected
    print(stats)


def verify_families():
    expected=set(product(range(2,8),range(2,5),['free','fifo']))
    for r in csv.DictReader(open('families.csv')):
        d,m,t=int(r['d']),int(r['M']),r['family']
        expected.remove((d,m,t))
        starts=range(1,d,2 if t=='free' else 1)
        groups=[(s,s+1,m) for s in starts]
        # One in the earlier slot, all remaining members in the later one.
        seats=tuple(sorted(z for s in starts for z in [s]+[s+1]*(m-1)))
        feasible=[]
        for ready in assignments(groups,True):
            if any(a>b for a,b in zip(ready,seats)):
                continue
            # Keep every same-day assignment and pair sorted leftovers.
            left=list(ready)
            late=[]
            for b in seats:
                if b in left:
                    left.remove(b)
                else:
                    late.append(b)
            assert all(x<y for x,y in zip(left,late))
            feasible.append((len(late),sum(x<y for x,y in zip(ready,seats))))
        result=tuple(map(min,zip(*feasible)))
        assert result==(int(r['shared_free']),int(r['shared_fifo']))
        assert result[t=='fifo']==len(starts)*(m-1)
    assert not expected
    print('36 family rows checked')


if __name__=='__main__':
    verify_grid()
    verify_families()
