"""Independent L3 synthetic check via contiguous blocks of sample times."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product

def pulse(n,k,w,h):
    counts=Counter(i*h+d for i in range(n) for d in range(w))
    streak=best=0
    for t in range(max(counts)+1):
        streak=streak+1 if counts[t]>=k else 0
        best=max(best,streak)
    return best

def allpulses():
    for n in range(1,13):
        for k,w,h in product(range(1,n+1),range(1,13),range(9)):
            size=max(0,w-(k-1)*h)
            expected=size+((n-k)*h if size>=h else 0)
            assert pulse(n,k,w,h)==expected
            yield n,k,w,h,expected

def generated(days,h):
    # Group transformed samples exactly. A feasible interval picks a contiguous block.
    samples=defaultdict(list)
    for i,t in product(range(3),range(days)):
        samples[t-i*h].append((t,1<<i))
    order=sorted(samples)
    yield (0,)*days
    for j,u in enumerate(order):
        row=[0]*days
        for l in range(j,len(order)):
            v=order[l]
            if v-u>=4:
                break
            for t,bit in samples[v]:
                row[t]+=bit
            if j>0 and l+1<len(order) and order[l+1]-order[j-1]<=1:
                continue
            # Independently construct rational witness by adding a sufficiently
            # small positive epsilon to both strict lower endpoints.
            eps=F(1,4*h.denominator)
            a=max(order[j-1]+eps if j else u-4,v+eps-4)
            b=max(v+eps,a+1)
            assert a<=u and b<=a+4 and (l+1==len(order) or b<=order[l+1])
            assert tuple(sum(1<<i for i in range(3) if a+i*h<=t<b+i*h)
                         for t in range(days))==tuple(row)
            yield tuple(row)

def enumerate_delays(days):
    breaks={F(s+offset,d) for d in (1,2) for s in range(1-days,days)
            for offset in (-4,-1,0,1,4)}
    breaks.update(map(F,range(-8,9)))
    points=sorted(breaks)
    tests=sorted(breaks|{(a+b)/2 for a,b in zip(points,points[1:])})
    found=defaultdict(set)
    for i,h in enumerate(tests):
        for row in generated(days,h):
            found[row].add(i)
    return tests,found

def intervals(tests,ix):
    chunks=[]
    for i in sorted(ix):
        if i-1 in ix:
            chunks[-1][-1]=i
        else:
            chunks.append([i,i])
    return ' '.join(('(' if a%2 else '[')+str(tests[a-a%2])+','+
                    str(tests[b+b%2])+(')' if b%2 else ']') for a,b in chunks)

def eligible():
    for row in product(range(1,8),repeat=5):
        sets=[[j for j,r in enumerate(row) if r&(1<<i)] for i in range(3)]
        if any(v and (len(v)==5 or len(v)!=v[-1]-v[0]+1) for v in sets):
            continue
        first=[v[0] for v in sets if v]
        ordered=len(set(first))==3 and (first==sorted(first) or first==sorted(first,reverse=True))
        yield row,ordered

if __name__=='__main__':
    scans=list(allpulses())
    print('pulse',len(scans),[max(t for n,k,w,h,t in scans if n==6 and k==j and w<5)
                              for j in range(1,7)])
    tests,found=enumerate_delays(4)
    print('3x4 feasible',len(found),'components',Counter(len(intervals(tests,v).split()) for v in found.values()))
    tests,found=enumerate_delays(5)
    counts=Counter()
    examples={}
    for row,ordered in eligible():
        hs=[tests[i] for i in found[row]]
        assert not any(h==0 for h in hs)
        kind='integer' if any(h.denominator==1 for h in hs) else 'fraction' if hs else 'none'
        counts[ordered,kind]+=1
        examples.setdefault((ordered,kind),(row,intervals(tests,found[row])))
    print(counts,examples)
    import csv
    from pathlib import Path
    root=Path(__file__).resolve().parent
    with (root/'pulse.csv').open() as fp:
        reader=csv.reader(fp)
        next(reader)
        assert sorted(tuple(map(int,r)) for r in reader)==sorted((*s,s[-1]) for s in scans)
    expected=dict(eligible())
    with (root/'handoffs.csv').open() as fp:
        for r in csv.DictReader(fp):
            row=tuple(map(int,r['masks'].split()))
            assert expected.pop(row)==int(r['ordered'])
            hs=[tests[i] for i in found[row]]
            assert int(r['integer'])==any(h.denominator==1 for h in hs)
            assert int(r['real'])==bool(hs)
            assert r['intervals']==intervals(tests,found[row])
            assert r['direction']==('east' if hs and min(hs)>0 else 'west' if hs and max(hs)<0 else 'none')
            if hs:
                a,b,h=map(F,r['witnesses'].split('|'))
                assert 1<=b-a<=4 and -8<=h<=8
                assert row==tuple(sum(1<<i for i in range(3) if a+i*h<=t<b+i*h)
                                  for t in range(5))
    assert not expected
    print('All pulse and handoff rows match')
