from itertools import groupby, pairwise, product
from functools import cache

def changes(bits):
    return sum(a!=b for a,b in pairwise(bits))

def longest(bits):
    return max((sum(g) for b,g in groupby(bits) if b),default=0)

@cache
def curve(idx,bits):
    # Return envelopes through saturation. One additional budget allows an isolated run.
    blocks = []
    for low,group in groupby(zip(idx,bits),key=lambda t:t[1]):
        if low:
            atoms = []
            for i,_ in group:
                if atoms and i==atoms[-1][1]+1:
                    atoms[-1] = (atoms[-1][0],i)
                else:
                    atoms.append((i,i))
            blocks.append(atoms)
    def cost(t):
        cuts = 0
        for block in blocks:
            start = block[0][0]
            for i,j in block:
                if j-i+1>t:
                    return float('inf')
                if j-start+1>t:
                    cuts += 1
                    start = i
        return cuts
    def lower(k):
        a,b = -1,idx[-1]+1
        while b-a>1:
            mid = (a+b)//2
            if cost(mid)<=k:
                b = mid
            else:
                a = mid
        return b
    filled = [bits[0]]
    isolated = 0
    for (i,a),(j,b) in pairwise(zip(idx,bits)):
        filled.extend([a or b]*(j-i-1)+[b])
        if not (a or b):
            isolated = max(isolated,j-i-1)
    top = longest(filled)
    return [(lower(k),max(top,isolated if k else 0))
            for k in range(1+max(1,sum(len(g)-1 for g in blocks)))]

def get(c,k):
    return c[min(k,len(c)-1)]

def check():
    count = pairs = 0
    for n in range(2,10):
        for keep in product(range(2),repeat=n-2):
            idx = (0,)+tuple(i+1 for i,v in enumerate(keep) if v)+(n-1,)
            truth = {}
            for z in product(range(2),repeat=n):
                x = tuple(z[i] for i in idx)
                extra = changes(z)-changes(x)
                assert extra>=0 and extra%2==0
                truth.setdefault(x,[]).append((extra//2,longest(z)))
                pairs += 1
            for x,vals in truth.items():
                c = curve(idx,x)
                for k in range(n+1):
                    runs = [r for t,r in vals if t<=k]
                    assert get(c,k)==(min(runs),max(runs)), (x,idx,k,vals)
                    count += 1
    print('full-record schedule pairs',pairs,'envelope checks',count)

if __name__=='__main__':
    check()
