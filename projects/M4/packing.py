"""An explicit obstruction to q symbols, requiring no optimization software."""
def pack(domains,edges,q,d,rule):
    for i,(lo,hi) in enumerate(domains):
        x=lo
        witnesses=[]
        while len(witnesses)<q:
            options=[]
            for u,v in edges:
                if i not in (u,v):continue
                j=u+v-i
                a,b=domains[j]
                for r,s in ([(d,d)] if rule=='p' else [(0,d),(d,0)]):
                    y=max(a,x+r)
                    if y<=b and y+s<=hi:options.append((y+s,j,y))
            if not options:break
            x,j,y=min(options)
            witnesses.append((x,j,y))
        if len(witnesses)==q:
            verify(domains,edges,q,d,rule,(i,witnesses))
            return i,witnesses
    return None

def verify(domains,edges,q,d,rule,proof):
    i,witnesses=proof
    assert len(witnesses)==q
    a,b=domains[i]
    for x,j,y in witnesses:
        assert tuple(sorted((i,j))) in edges and domains[j][0]<=y<=domains[j][1]
        assert a<x<=b
        assert (x-y>=d and y-a>=d) if rule=='p' else (x-y>=d and y>=a or y-a>=d and x>=y)
        a=x

def ladder(domains,edges,q,d):
    """Count available gaps on common arithmetic progressions."""
    from itertools import combinations
    residues={r%d for lo,hi in domains for r in (lo,hi+1)}
    for offset in sorted(residues):
        coords=[((lo-offset+d-1)//d,(hi-offset)//d) for lo,hi in domains]
        needed=0
        available=set()
        active=[]
        for i,(a,b) in enumerate(coords):
            if b-a+1<=q:continue
            if not all((j,i) in edges for j in active):break
            active.append(i)
            needed+=b-a+1-q
            available.update(range(a,b))
            if needed>len(available):return offset,tuple(active)
    return None
