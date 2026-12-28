"""Compare exact history enumeration against endpoint algorithms."""
import csv,gzip
from collections import Counter
from functools import cache
from itertools import groupby,combinations_with_replacement
from generate import H,LIMIT,pack

def margins():
    valid = set()
    for n in range(1,LIMIT+1):
        times = list(combinations_with_replacement(range(H),n))
        encoded = {t:pack([t.count(i) for i in range(H)]) for t in times}
        for a in times:
            for d in times:
                # d uses zero-based last occupied day, not release time
                if all(s<=t for s,t in zip(a,d)):
                    valid.add((encoded[a],encoded[d]))
    return valid

@cache
def partitions(n,limit=LIMIT):
    if not n:
        return [()]
    return [(k,)+q for k in range(1,min(limit,n)+1) for q in partitions(n-k,k)]

def priority(a,d,g,k):
    starts = 0
    ends = []
    for t in range(H+1):
        prev = ends[-1] if ends else 0
        ends.append(min(prev+d[t],starts))
        starts = min(starts+a[t],k+(ends[t-g] if t>=g else 0))
    assert ends[-1]==starts
    return starts

def paired(a,d,g,stack):
    pending,jobs = [],[]
    for t in range(H+1):
        for i in range(d[t]):
            jobs.append((pending.pop(-1 if stack else 0),t+g))
        pending.extend([t]*a[t])
    assert not pending
    jobs.sort()
    def best(k):
        kept = []
        lost = 0
        for s,e in jobs:
            kept = [z for z in kept if z>s]
            kept.append(e)
            if len(kept)>k:
                kept.remove(max(kept))
                lost+=1
        return len(jobs)-lost
    return tuple(best(k) for k in range(sum(a)+1))

def repeats(n,p,f):
    return {r for r in range(min(p,n-p)+1) if f[r]>=n-p+r}

def evaluate(g,rows,valid,examples):
    tab = Counter(dict(margins=0,histograms=0,stack_errors=0,priority_errors=0,
                       fifo_errors=0,histogram_errors=0,total_P=0,feasible_P=0,
                       repeat_errors=0,fifo_repeat=0,tighter=0,tighter_feasible=0,
                       no_gap_repeat=0,no_gap_feasible=0))
    remaining = valid.copy()
    for (a0,d0),group in groupby(rows,lambda x:x[1:3]):
        remaining.remove((a0,d0))
        a = tuple(map(int,a0))+(0,)
        d = (0,)+tuple(map(int,d0))
        n = sum(a)
        actual = {tuple(map(int,row[3])) for row in group}
        tab['margins']+=1
        tab['histograms']+=len(actual)
        f = tuple(max(sum(q[:k]) for q in actual) for k in range(n+1))
        st = paired(a,d,g,True)
        fifo = paired(a,d,g,False)
        pr = tuple(priority(a,d,g,k) for k in range(n+1))
        gapless = tuple(priority(a,d,0,k) for k in range(n+1)) if g else pr
        hist = {q for q in partitions(n) if all(sum(q[:k])<=st[k] for k in range(1,len(q)+1))}
        def compare(label,x,y,p=0):
            if x!=y:
                tab[label]+=1
                if isinstance(x,set):
                    x,y = sorted(x),sorted(y)
                examples.setdefault((g,label),(g,label,a0,d0,p,x,y))
        compare('priority_errors',f,pr)
        compare('stack_errors',f,st)
        compare('fifo_errors',f,fifo)
        compare('histogram_errors',actual,hist)
        for p in range(1,n+1):
            tab['total_P']+=1
            r = {sum(v>=2 for v in q) for q in actual if len(q)==p}
            tab['feasible_P']+=bool(r)
            compare('repeat_errors',r,repeats(n,p,st),p)
            compare('fifo_repeat',r,repeats(n,p,fifo),p)
            compare('no_gap_repeat',r,repeats(n,p,gapless),p)
            compare('tighter',r,set(range(min(p,n-p)+1)),p)
            if r:
                compare('no_gap_feasible',r,repeats(n,p,gapless),p)
                compare('tighter_feasible',r,set(range(min(p,n-p)+1)),p)
    assert not remaining
    return dict(gap=g,**tab)

if __name__=='__main__':
    valid = margins()
    examples = {}
    with gzip.open('raw.csv.gz','rt') as f:
        r = csv.reader(f)
        next(r)
        result = [evaluate(int(g),rows,valid,examples) for g,rows in groupby(r,lambda x:x[0])]
        assert [r['gap'] for r in result]==[0,1,2]
    with open('results.csv','w') as f:
        w = csv.DictWriter(f,fieldnames=list(result[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(result)
    with open('examples.csv','w') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(['gap','comparison','starts','ends','P','truth','alternative'])
        w.writerows(examples.values())
