"""Exhaustive anonymous daily records from unordered sets of complete histories."""
import gzip
H = 6
LIMIT = 6

def histories(g, earliest=0, path=()):
    if path:
        yield path
    for s in range(earliest,H):
        for e in range(s+1,H+1):
            yield from histories(g,e+g,path+((s,e),))

def generate(g):
    choices = sorted(histories(g),key=len)
    starts = [0]*H
    ends = [0]*H
    seen = set()
    def extend(n=0,index=0,hist=()):
        for i in range(index,len(choices)):
            h = choices[i]
            total = n+len(h)
            if total>LIMIT:
                break
            for s,e in h:
                starts[s]+=1
                ends[e-1]+=1
            lam = (len(h),)+hist
            seen.add((tuple(starts),tuple(ends),lam))
            if total<LIMIT:
                extend(total,i,lam)
            for s,e in h:
                starts[s]-=1
                ends[e-1]-=1
    extend()
    return sorted(seen)

def pack(v):
    return ''.join(map(str,v))

if __name__=='__main__':
    with gzip.GzipFile('raw.csv.gz','wb',mtime=0) as f:
        f.write(b'gap,starts,ends,counts\n')
        for g in range(3):
            for a,d,lam in generate(g):
                f.write(f'{g},{pack(a)},{pack(d)},{pack(lam)}\n'.encode())
