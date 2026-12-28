from mpmath import mp

mp.dps = 70
a = mp.mpf(4)/5
p = -mp.mpf(1)/2


def sample(t, m):
    b, c = p+m*t, p-(3-m)*t
    d = (c+a)/(1+a*c)
    assert abs(b) <= -p and abs(d) <= -p
    r = [(1-a*d)*(1+b*z)/(1+d*(z-a)/(1-a*z)) for z in (1,mp.j,-1)]
    return abs(b), abs(d), r


prev = None
print("n t b_gap d_gap output_gap successive_ratios")
for n in range(5,19):
    t = mp.mpf(2)**-n
    B,D,R = sample(t,1)
    b,d,r = sample(t,2)
    v = [abs(B-b),abs(D-d),max(abs(i-j) for i,j in zip(R,r))]
    ratios = [u/w for u,w in zip(prev,v)] if prev else [mp.nan]*3
    print(n, *(mp.nstr(x,15) for x in [t,*v,*ratios]))
    prev = v
assert all(abs(x/y-1)<.01 for x,y in zip(ratios,(2,2,4)))
