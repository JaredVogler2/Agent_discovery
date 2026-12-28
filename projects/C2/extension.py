"""Exact post-result checks on all initial triples and the specified fresh family."""
from analyze import csv,Q,pack,write,lcm,energy
from itertools import combinations, combinations_with_replacement, product
from math import gcd

def triple(n):
    L=lcm(*n)
    h=[L//x for x in n]
    g=[gcd(h[i],h[j]) for i,j in combinations(range(3),2)]
    total=connected=amount=best=0
    witness=None
    for b,c in product(range(g[0]),range(gcd(h[2],lcm(*h[:2])))):
        phase=(0,b,c)
        ties=sum([b%g[0]==0,c%g[1]==0,(c-b)%g[2]==0])
        total+=1
        connected+=ties>=2
        value=energy(L,h,phase)
        if value>best:
            best=value
            amount=0
            witness=phase
            disconnected=0
        if value==best:
            amount+=1
            disconnected+=ties<2
    assert total==g[0]*g[1]*g[2]
    assert connected==sum(g)-2 and not disconnected
    return L,h,total,connected,best,amount,witness

def check(n,L,h,best):
    a=n[0]//2
    if n[0]%2 or any(t%a for t in n):return ['']*4
    _,b,c=(t//a for t in n)
    d=gcd(b,c)
    x=b//d
    aligned=energy(L,h,[0]*3)
    baseline=energy(L,h[1:],[0]*2)
    odd=(b%2 and c%2)
    p=(0,(h[0]-1)%h[1] if odd else 0,0)
    expected=Q(15*(b-d),a*b*c*c) if odd else Q(0)
    assert best==baseline-(2*a*x if odd else 0)==energy(L,h,p)
    assert Q(30*(best-aligned),L**2)==expected
    return [a,baseline,pack(p),expected]

def main():
    original={}
    for r in csv.DictReader(open('phases.csv')):
        n=tuple(map(int,r['counts'].split()))
        if len(n)==3:original[n]=r
    assert set(original)==set(combinations_with_replacement(range(2,21),3))
    fresh=[(2,b,c) for c in range(21,41) for b in range(2,c+1)]
    rows=[]
    for tag,ns in [('original',original),('fresh',fresh)]:
        for n in ns:
            L,h,total,count,best,amount,p=triple(n)
            if tag=='original':
                r=original[n]
                assert [L,total,best,amount]==[int(r[x]) for x in ['ticks','states','worst','ntied']]
            rows.append([tag,pack(n),L,total,count,best,amount,pack(p),*check(n,L,h,best)])
        block=[v for v in rows if v[0]==tag]
        print(tag,'cases states connected',len(block),sum(v[3] for v in block),sum(v[4] for v in block))
        print('family base scaled positive',sum(v[8]==1 for v in block),
              sum(bool(v[8]) and v[8]>1 for v in block),sum(bool(v[-1]) for v in block))
    write('extension','grid counts ticks states connected worst ntied phase scale baseline predicted_phase gain',rows)

if __name__=='__main__':main()
