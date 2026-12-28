"""Exact small-grid and numerical ramp experiments. Python 3.12 standard library."""
import csv
import math
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRUTH = (1/16,1/8,1/4,1/2,1,2)
MIN,MAX = 1/64,8


def write(name,rows):
    with (HERE/name).open('w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows(rows)


def orders(t,q):
    """All weak latent orders via cells separated by B values of ties."""
    cuts = sorted({(j-i)/(q**i-q**j) for i,j in combinations(t,2)})
    points = cuts+[cuts[0]/2,2*cuts[-1]]+[(x+y)/2 for x,y in zip(cuts,cuts[1:])]
    answer = set()
    for b in points:
        state = [-i-b*q**i for i in t]
        answer.add(tuple(tuple(i for i,x in enumerate(state) if x==v)
                         for v in sorted(set(state))))
    return answer


def interpolate(order, y, radius2):
    lower = -100
    for block in order:
        lower = max(lower,max(2*y[i]-radius2 for i in block))
        if lower>min(2*y[i]+radius2 for i in block):
            return False
    return True


def exact():
    rows = [['times','observations','twice_radius','feasible_q_bits']]
    for t in ((0,1,2,3,4),(0,1,3,6,10)):
        # Cache independent order witnesses and analytic constraints.
        candidates = []
        for j in range(1,16):
            q = Q(j,16)
            cuts = {(a,b):(t[b]-t[a])/(q**t[a]-q**t[b]) for a,b in combinations(range(5),2)}
            candidates.append((orders(t,q),cuts))
        for y in product(range(3),repeat=5):
            for radius2 in (0,1):
                bits = ''
                for arrangements,cuts in candidates:
                    lower = max((cut for (a,b),cut in cuts.items() if y[b]>y[a]+radius2),default=0)
                    upper = min((cut for (a,b),cut in cuts.items() if y[b]<y[a]-radius2),default=math.inf)
                    feasible = any(interpolate(order,y,radius2) for order in arrangements)
                    assert (lower<upper)==feasible
                    bits += '1' if feasible else '0'
                assert '0' not in bits.strip('0')
                rows.append([' '.join(map(str,t)),''.join(map(str,y)),radius2,bits])
    write('exact.csv',rows)
    print('Exact comparisons',15*(len(rows)-1),'empty profiles',sum('1' not in r[3] for r in rows[1:]))


def constraints(samples,epsilon,adjacent=False):
    # (i,j) bounds on B, with i,j indexes on the uniform time grid.
    lower,upper = [],[]
    n = len(samples)-1
    for i in range(n):
        for j in range(i+1,i+2 if adjacent else n+1):
            if samples[j]-samples[i]>2*epsilon:
                lower.append((i,j))
            if samples[i]-samples[j]>2*epsilon:
                upper.append((i,j))
    return lower,upper


def correction(d,rate):
    z = d*rate
    if z<0.01:
        return z*z*(1/6+z*z*(-1/180+z*z/2835))/rate
    return math.log(math.sinh(z)/z)/rate


def bounds(lower,upper,step):
    # Retain tightest midpoint per width before comparing all lower/upper pairs.
    L,U = {},{}
    for i,j in lower:
        L[j-i] = max(i+j,L.get(j-i,-1))
    for i,j in upper:
        U[j-i] = min(i+j,U.get(j-i,10**6))
    left,right = 1/MAX,1/MIN
    for w,m in L.items():
        for v,n in U.items():
            if w==v:
                assert m<n
                continue
            def g(rate):
                return (m-n)*step/2-correction(w*step/2,rate)+correction(v*step/2,rate)
            if g(left)<0 and g(right)<0:
                continue
            assert min(g(left),g(right))<0, 'empty solution'
            a,b = left,right
            for _ in range(60):
                mid = (a+b)/2
                # g decreases if the lower comparison spans more time.
                if (g(mid)>=0)==(w>v):
                    a=mid
                else:
                    b=mid
            if w>v:
                left=(a+b)/2
            else:
                right=(a+b)/2
    return 1/right,1/left


def grid_check(lower,upper,step,n,bound):
    skipped = 0
    for j in range(1,513):
        tau = j/64
        if min(abs(tau-x) for x in bound)<=1e-8:
            skipped += 1
            continue
        e = [math.exp(-i*step/tau) for i in range(n+1)]
        lo = max(((k-i)*step/(e[i]-e[k]) for i,k in lower),default=0)
        hi = min(((k-i)*step/(e[i]-e[k]) for i,k in upper),default=math.inf)
        assert (lo<hi)==(bound[0]<tau<bound[1]), (bound,tau)
    return skipped


def readings(T,tau,n,label):
    result = []
    for i in range(n+1):
        s = i/n
        a = tau/T
        x = 1-s+a-2*a*math.exp(-s/a)/(1+math.exp(-1/a))
        result.append(0. if label=='flat' else x+x**3+(0.001*(-1)**i if label=='bounded' else 0))
    return result


def width(interval):
    return math.log2(interval[1]/interval[0])


def run():
    raw = [['tau','T','N','mode','radius','samples']]
    outcomes = [['tau','T','N','mode','lower','upper','width','adjacent_lower','adjacent_upper',
                 'adjacent_width','skipped','adjacent_skipped']]
    joined = [['tau','N','mode','lower','upper','width','gain']]
    for tau,n,label in product(TRUTH,(8,16,32,64),('exact','bounded','flat')):
        both = []
        for T in (1,2):
            samples = readings(T,tau,n,label)
            eps = 0.001 if label=='bounded' else 0.
            raw.append([tau,T,n,label,eps,' '.join(map(repr,samples))])
            intervals,skips = [],[]
            for adjacent in (False,True):
                lo,hi = constraints(samples,eps,adjacent)
                interval = bounds(lo,hi,T/n)
                assert interval[0]<=tau<=interval[1]
                intervals.append(interval)
                skips.append(grid_check(lo,hi,T/n,n,interval))
            full,adj = intervals
            assert adj==(MIN,MAX)
            outcomes.append([tau,T,n,label,*full,width(full),*adj,width(adj),*skips])
            both.append(full)
        joint = max(x[0] for x in both),min(x[1] for x in both)
        assert joint[0]<=tau<=joint[1]
        joined.append([tau,n,label,*joint,width(joint),min(map(width,both))-width(joint)])
    write('samples.csv',raw)
    write('intervals.csv',outcomes)
    write('joined.csv',joined)
    print('Compared and skipped grid points',len(raw[1:])*2*512-sum(sum(r[-2:]) for r in outcomes[1:]),
          sum(sum(r[-2:]) for r in outcomes[1:]))
    print('Best full N64 exact T1',min((r[5]/r[4],r[0]) for r in outcomes[1:] if r[1:4]==[1,64,'exact']))
    print('Largest gains',max(r[9]-r[6] for r in outcomes[1:]),max(r[-1] for r in joined[1:]))


def crossings():
    rows = [['tau','outer_start','outer_end','inner_start','inner_end','latent_error','recovered_tau']]
    for tau in TRUTH:
        pairs = []
        errors = []
        for d in (0.10,0.05):
            m = 0.4+correction(d,1/tau)
            a,b = m-d,m+d
            pairs.append((a,b))
            errors.append(abs(b-a-tau*(math.exp((0.4-a)/tau)-math.exp((0.4-b)/tau))))
        shift = (sum(pairs[0])-sum(pairs[1]))/2
        left,right = 1/MAX,1/MIN
        for _ in range(60):
            mid = (left+right)/2
            if correction(0.10,mid)-correction(0.05,mid)<shift:
                left=mid
            else:
                right=mid
        recovered = 2/(left+right)
        assert max(errors)<1e-8 and abs(tau-recovered)<1e-8
        rows.append([tau,*pairs[0],*pairs[1],max(errors),recovered])
    write('crossings.csv',rows)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    exact()
    crossings()
    run()
