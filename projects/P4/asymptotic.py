"""Follow-up designs. S is inverse normalized margin."""
from design import Q,pairs
from exact import verify,weights
import csv

def design(m):
    h=m//2
    dom=[]
    if m%2==0:
        p=m+1
        for j in [*range(1,h+1,2),*range(h-h%2,0,-2)]:
            dom += [(2*j-1,2*j),(m+2*j,m+2*j+1)]
    else:
        p=m
        for j in range(h+1,0,-1):
            dom.append((m+2*j,m+2*j-1))
            if j>1: dom.append((2*j-3,2*j-2))
    left=[p,dom[0][0]]
    path=[x[1] for x in dom[:-1]]
    spokes=[x[0] for x in dom[1:-1]]
    right=list(dom[-1])
    return left+path+spokes+right,right+path[::-1]+spokes[::-1]+left

def balance(m,t):
    w=weights(m,t)
    assert all(w)
    for d in (0,1):
        c=[0]*(m+1)
        for (i,j),x,z in zip(pairs(m),t,w,strict=True):
            c[i]+=x**d*z
            c[j]-=x**d*z
        assert not any(c)
    return sum(map(abs,w))/abs(w[0])

def bounds(m,t):
    w=weights(m,t)
    depths=[0,1]+list(range(1,m))+list(range(2,m))+[m,m]
    for x,d in zip(w,depths,strict=True):
        assert abs(x)<=abs(w[0])*(2*m+1-d)**d
    return sum((2*m+1-d)**d for d in depths)

with open('extrema.csv') as f:
    limits={(int(r['m']),r['kind']):Q(r['L']) for r in csv.DictReader(f)}
with open('growth.csv','w') as f:
    writer=csv.writer(f)
    writer.writerow(['m','S_D_per_m_pow_m','S_reflected','S_upper_per_m_pow_m','K_lower_per_m_pow_m','K_upper_per_m_pow_m'])
    for m in [*range(2,33),64,128,256,512,1024]:
        s=[]
        for t in design(m):
            assert sorted(t)==list(range(1,2*m+2))
            rev=[2*m+2-v for v in t]
            S=balance(m,t)
            U=bounds(m,t)
            assert 2<=S<=U and S==balance(m,rev)
            if m<=256: assert S==1/verify(m,t)[0]==1/verify(m,rev)[0]
            if m<=4: assert limits[m,'min']<=1/S<=limits[m,'max']
            s.append(S)
        writer.writerow([m,*[format(float(z),'.12g') for z in
             (s[0]/m**m,s[1],Q(U,m**m),s[0]/s[1]/m**m,Q(U,2*m**m))]])
