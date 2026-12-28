"""Independent direct controls and tests of the coefficient representation."""
from itertools import product,accumulate
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
from inputs import baselines,profiles,write
from certificate import prepare,query,controls,probes

def energy(series):
    return max(accumulate(series[1:],initial=0))

@lru_cache(None)
def patterns(H,D,R):
    return [(0,*v[:H-1],*([R]*D),*v[H-1:],0)
            for v in product(range(R+1),repeat=2*(H-1))]

def brute(p,H,D,R):
    high=energy(p)
    for start in range(len(p)-2*H-D+1):
        best=None
        for u in patterns(H,D,R):
            previous=p[start]
            for j in range(1,len(u)):
                v=p[start+j]+u[j]
                if abs(v)>2 or abs(v-previous)>2:
                    break
                previous=v
            else:
                seq=list(p)
                for j,v in enumerate(u):
                    seq[start+j]+=v
                peak=energy(seq)
                best=peak if best is None else min(best,peak)
        if best is None:
            return None
        high=max(high,best)
    return high

def continuous(p,D,R):
    # H=2 gives two nonadjacent free actual powers. Every original box and
    # ramp constraint intersects one of two independent closed intervals.
    # Evaluate all rectangle vertices. The lower corner minimizes all prefixes.
    high=energy(p)
    for a in range(len(p)-4-D+1):
        s=a+2
        e=s+D-1
        u=list(p)
        for t in range(s,e+1):
            u[t]+=R
            if abs(u[t])>2:
                return None
        allowed=[]
        for t in (s-1,e+1):
            lo=max(-2,p[t],u[t-1]-2,u[t+1]-2)
            hi=min(2,p[t]+R,u[t-1]+2,u[t+1]+2)
            if lo>hi:
                return None
            allowed.append((lo,hi))
        candidates=[]
        for x,y in product(*allowed):
            u[s-1]=x
            u[e+1]=y
            assert all(abs(i-j)<=2 for i,j in zip(u,u[1:]))
            candidates.append(energy(u))
        high=max(high,min(candidates))
    return high

def check_tiny():
    table=[]
    for T in (5,6,7):
        for H,D in product((1,2,3),(1,2)):
            if T<2*H+D-1:
                continue
            integer,fraction=Counter(),Counter()
            for p in baselines(T):
                profile=prepare(p,2,2,H,D)
                for R in (0,1,2):
                    trial=query(profile,R)
                    assert trial==brute(p,H,D,R),(p,H,D,R,trial)
                    if trial is None:
                        integer['impossible']+=1
                        continue
                    peak,B=controls(p,H,D,R)
                    assert B<=trial<=B+2*(H-1)*R
                    integer['excess' if trial>B else 'equal']+=1
                    if R and H>1 and trial==B+2*(H-1)*R:
                        integer['sharp']+=1
                if (T,H,D) in ((5,2,2),(6,2,1)):
                    for R in probes(profile):
                        q=query(profile,R)
                        assert q==continuous(p,D,R),(p,D,R,q)
                        fraction['feasible' if q is not None else 'impossible']+=1
            table.append((T,H,D,integer['impossible'],integer['equal'],integer['excess'],
                          integer['sharp'],fraction['feasible'],fraction['impossible']))
            print(table[-1],flush=True)
    write('summary.csv','T H D infeasible equal excess upper_positive fraction_ok fraction_infeasible',table)
    print('Totals',*[sum(row[j] for row in table) for j in range(3,9)])

def extremum_times(x):
    lo,hi=min(x),max(x)
    return lo,hi,[i for i,j in enumerate(x) if j==lo],[i for i,j in enumerate(x) if j==hi]

def check_pairs():
    rows=[]
    for H,D,K in product(range(2,7),range(1,6),(1,2,4,8,16)):
        A,B=profiles(H,D,K)
        assert (len(A),A[0],A[-1],sum(A))==(len(B),B[0],B[-1],sum(B))==(len(A),0,0,0)
        assert extremum_times(A)==extremum_times(B)
        SA=list(accumulate(A[1:],initial=0))
        SB=list(accumulate(B[1:],initial=0))
        assert extremum_times(SA)==extremum_times(SB)
        assert SA.index(max(SA))>=H+D-1
        for w in range(1,K+1):
            assert Counter(A[i:i+w] for i in range(len(A)-w+1))==Counter(
                   B[i:i+w] for i in range(len(B)-w+1))
        P=4*(H-1)+2
        for i,p in enumerate((A,B)):
            prof=prepare(p,P,2,H,D)
            for R in (F(1),F(1,2)):
                peak,B0=controls(p,H,D,R)
                E=query(prof,R)
                assert B0==peak+D*R
                assert E==B0+(1-i)*2*(H-1)*R
                rows.append((H,D,K,i,R,len(p)-1,prof[0],peak,B0,E,' '.join(map(str,prof[1]))))
    write('pairs.csv','H D K member R T Rmax peak B E coefficients',rows)
    print('paired tests',len(rows),'rows')

if __name__=='__main__':
    check_tiny()
    check_pairs()
