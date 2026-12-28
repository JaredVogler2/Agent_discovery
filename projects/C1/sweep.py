"""Exhaustively test attainable Gini numerators for small sorted integer samples."""
import csv,gzip,io
from collections import defaultdict,Counter
from itertools import accumulate
from support import rounded,interval,values,support

def partitions(n,t,lower=0):
    if n==1:
        if t>=lower:yield (t,)
        return
    for first in range(lower,t//n+1):
        for tail in partitions(n-1,t-first,first):
            yield (first,)+tail

def score(x):
    return sum(abs(a-b) for i,a in enumerate(x) for b in x[:i])

def main():
    stat=Counter()
    sharp=defaultdict(int)
    with gzip.GzipFile('raw.csv.gz','wb',mtime=0) as f, io.TextIOWrapper(f) as out:
        writer=csv.writer(out,lineterminator='\n')
        writer.writerow('N T resolution ranks shares sample_count numerators'.split())
        for n in range(3,9):
            for t in range(1,25):
                samples=[(tuple(accumulate(x)),score(x)) for x in partitions(n,t)]
                stat['samples']+=len(samples)
                allh={h for _,h in samples}
                designs=[(0,())]+[(q,r) for q in (10,100) for r in
                                [(i,) for i in range(1,n)]+[tuple(range(1,n))]]
                for q,ranks in designs:
                    classes=defaultdict(list)
                    for prefix,h in samples:
                        key=tuple(rounded(prefix[i-1],t,q) for i in ranks)
                        classes[key].append(h)
                    for key,a in sorted(classes.items()):
                        bounds={i:interval(z,t,q) for i,z in zip(ranks,key)}
                        bits,witness=support(n,t,bounds)
                        exact=sorted(set(a))
                        assert list(values(bits))==exact
                        for h in exact:
                            x=witness(h)
                            assert len(x)==n and sum(x)==t and tuple(sorted(x))==x and min(x)>=0
                            assert score(x)==h and h%2==((n-1)*t)%2
                            assert key==tuple(rounded(sum(x[:i]),t,q) for i in ranks)
                        plain=lambda seq:' '.join(map(str,seq))
                        writer.writerow([n,t,q,plain(ranks),plain(key),len(a),plain(exact)])
                        stat['classes']+=1
                        stat['witnesses']+=len(exact)
                        for l,h in zip(exact,exact[1:]):
                            assert h-l<=2*(n-1)
                            sharp[n,'any']=max(sharp[n,'any'],h-l)
                            if any(l<v<h for v in allh):
                                assert h-l<=2*(n-2)
                                sharp[n,'within']=max(sharp[n,'within'],h-l)
                                stat['new gaps']+=1
                        for g in (10,100):
                            rival={rounded(h,n*t,g) for h in allh if exact[0]<=h<=exact[-1]}
                            actual={rounded(h,n*t,g) for h in exact}
                            fp=rival-actual
                            stat[g,'false bins']+=len(fp)
                            stat[g,'affected classes']+=bool(fp)
                            if n*t>=2*g*(n-2):
                                stat[g,'threshold classes']+=1
                                assert not fp
    print('max gaps:',dict(sharp))
    print('summary:',dict(stat))
    assert stat[100,'false bins'] and all(sharp[n,'any']==2*(n-1)
              and sharp[n,'within']==2*(n-2) for n in range(4,9))

if __name__=='__main__':
    main()
