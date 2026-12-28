"""Project exact line-pair feasibility onto anchor order using Fourier elimination."""
from analysis import bands,ANCH,PAIRS,F

def overlap(i,k,h,m,slip,eps):
    A=bands(slip)
    low=max(t*l-eps for t,(l,u) in zip(ANCH,A))
    high=min(t*u+eps for t,(l,u) in zip(ANCH,A))
    # inequalities a*x+b <= y <= c*x+d for anchor x, companion y
    lower=[]
    upper=[]
    for j,r,n in [(i,k,0),(1-i,h,m)]:
        l,u=A[j]
        s=F(r,ANCH[j])
        lower.extend([(0,l*r+n-eps),(s,n-(s+1)*eps)])
        upper.extend([(0,u*r+n+eps),(s,n+(s+1)*eps)])
    for a,b in lower:
        for c,d in upper:
            if a==c:
                if b>d:return None
            elif a<c:low=max(low,(d-b)/(a-c))
            else:high=min(high,(d-b)/(a-c))
    return (low,high) if low<=high else None

for slip,factor in [(15,1),(5,1),(30,1),(15,2)]:
    e=F(15*factor,1600)
    for name,pair in PAIRS.items():
        for i,k in enumerate(pair):
            possible=[(h,m) for h in range(1,8) for m in range(-2,3) if overlap(i,k,h,m,slip,e)]
            print(slip,factor,name,'IO'[i],possible)
