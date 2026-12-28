"""Registered G3 finite sweep. Run with Python 3.11+ from this directory."""
import csv
from collections import defaultdict
from fractions import Fraction
from itertools import product


def measure(w):
    n = len(w)
    counts = [sum((w+w)[i:i+4]) for i in range(n)]
    return sum(k*k for k in counts), sum(k*k for k in counts[:-3])


def runs(w):
    cuts = [i for i,b in enumerate(w) if b != w[i-1]]
    return [((i-j) % len(w)) for j,i in zip(cuts, cuts[1:]+cuts[:1])]


def endpoint(n,m,r,low):
    if not r:
        return 16*m,16*m,'1'*m+'0'*(n-m)
    def counts(c):
        if low:
            s=max(0,2*r-c)
            return s,max(0,3*r-2*s-c)
        s=r-int(c>r)
        return s,r-s-int(c>2*r-s)
    (x,u),(y,v) = map(counts,(m,n-m))
    cap = 2*min(x,y) if low else 2*max(0,x+y-r)
    adj = cap-int(0<x==y<r) if low else cap+int(x+y==r and x*y>0)
    base=16*m-20*r+2*(4*(x+y)+u+v)
    # Black singleton runs occupy the first x positions. Optimize contact
    # against white singletons for the minimum, white nonsingletons otherwise.
    t=y if low else r-y
    black=set(range(x))
    white={(i-int(t>x))%r for i in range(t)}
    if not low:
        white=set(range(r))-white
    def assign(c,ones,twos):
        a=[1 if i in ones else 3 for i in range(r)]
        for i in [i for i,z in enumerate(a) if z==3][:twos]:
            a[i]=2
        if sum(a)<c:
            a[a.index(3)]+=c-sum(a)
        return a
    w=''.join('1'*b+'0'*a for b,a in zip(assign(m,black,u),assign(n-m,white,v)))
    return base-2*adj,base-2*cap,w


def main():
    summary=defaultdict(list)
    ordinary=None
    nwords=errors=0
    for n in range(4,18):
        for w in product((0,1), repeat=n):
            nwords+=1
            m=sum(w)
            a=runs(w)
            r=len(a)//2
            h,linear=measure(w)
            pairs=sum(i==j==1 for i,j in zip(a,a[1:]+a[:1]))
            pred=16*m-20*r+2*(4*a.count(1)+a.count(2)-pairs)
            errors=max(errors,abs(h-pred))
            if ordinary is None:
                rot=w[1:]+w[:1]
                h2,linear2=measure(rot)
                assert h2==h
                if linear!=linear2:
                    ordinary=(''.join(map(str,w)),linear,linear2,h)
            summary[n,m,r].append((h,''.join(map(str,w))))
    expected={(n,m,r) for n in range(4,18) for m in range(n+1)
              for r in range(int(0<m<n),min(m,n-m)+1)}
    assert set(summary)==expected
    gains=[0,0]
    wide=0
    maxspan=(Fraction(-1),None)
    with open('raw.csv','w',newline='') as out:
        writer=csv.writer(out,lineterminator='\n')
        writer.writerow(['N','M','R','records','min_H','max_H','min_word','max_word'])
        for (n,m,r),vals in sorted(summary.items()):
            lo,hi=min(vals),max(vals)
            writer.writerow([n,m,r,len(vals),lo[0],hi[0],lo[1],hi[1]])
            wide+=hi[0]>lo[0]
            maxspan=max(maxspan,(Fraction(hi[0]-lo[0],n),(n,m,r)))
            for j,obs in enumerate((lo,hi)):
                pred,baseline,w=endpoint(n,m,r,j==0)
                t=tuple(map(int,w))
                assert len(t)==n and sum(t)==m and len(runs(t))==2*r
                assert measure(t)[0]==pred
                errors=max(errors,abs(pred-obs[0]))
                gains[j]+=int(pred!=baseline)
                assert (pred>=baseline if j==0 else pred<=baseline)
    print('words, classes, nonzero widths:',nwords,len(expected),wide)
    print('maximum absolute residual:',errors)
    print('tightened endpoints, lower and upper:',*gains)
    print('largest variance span, last maximizing (N,M,R):',*maxspan)
    print('ordinary example, H_open before/after left shift, H_circular:',*ordinary)
    assert not errors and min(gains)>0 and wide and ordinary


if __name__=='__main__':
    main()
