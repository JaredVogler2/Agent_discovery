"""Additional exact tests of the mathematical reductions. No external packages."""
from itertools import product,combinations_with_replacement
import json

from lex_check import oracle as dbm


def first(x, ends, weak=False, a=0):
    for i in range(a,len(ends)):
        if all(x[i] < x[j] or (weak and x[i]==x[j]) for j in range(i+1,ends[i]+1)):
            return i
    return None


def play_and_windows():
    choices=list(combinations_with_replacement(range(3),2))
    checked=0
    for boxes in product(choices,repeat=6):
        L,U=zip(*boxes)
        if any(abs(t[i]-t[i+1])>1 for t in (L,U) for i in range(5)):
            continue
        for w in range(1,6):
            ends=[i+w for i in range(6-w)]
            expected=next((i for i,e in enumerate(ends)
                           if min(U[:i+1]) < min(L[i+1:e+1])),None)
            p=U[0]
            x=[p]
            b=None
            for i in range(1,6):
                floor=min(L[i:i+w]) if i<=6-w else min(L)
                nxt=max(floor,min(p,U[i]))
                if nxt>p and b is None:
                    b=i-1
                x.append(L[i] if b is not None else max(nxt,L[i]))
                p=nxt
            assert all(l<=t<=u for (l,u),t in zip(boxes,x))
            assert all(abs(t-u)<=1 for t,u in zip(x,x[1:]))
            assert first(x,ends)==expected==b
            checked+=1
    assert checked==58000
    # Check both directions for EVERY right-end vector of a five-site search
    # with six total sites, allowing starts at any candidate.
    good=bad=0
    for e in product(*(range(i+1,6) for i in range(5))):
        backward=next((i for i in range(4) if e[i]>e[i+1]),None)
        if backward is not None:
            a=backward
            x=[1]*6
            x[a]=0
            x[a+1]=2
            x[e[a]]=-1
            for weak in (True,False):
                assert min(x[a+1:e[a]+1])<0<min(x[a+2:e[a+1]+1])<2
                assert first(x,e[:a+2],weak,a) is None
            bad+=1
        else:
            for x in product(range(3),repeat=6):
                for weak in (False,True):
                    for a in range(5):
                        b=next((i for i in range(a,5) if
                            min(x[a:i+1])+int(not weak)<=min(x[i+1:e[i]+1])),None)
                        assert b==first(x,e,weak,a)
            good+=1
    return dict(projection=checked,nondecreasing_vectors=good,backward_vectors=bad,
                fixed_window_schedule_checks=good*3**6*2*5)


def pinned(count):
    # Transform directly to stage coordinates, doubled so midpoint pins are
    # integral. DBM bounds use another factor two and encode open ends exactly.
    tested=avoided=positive=open_ends=0
    for box,steps,stages,a,H in dbm.random_cases(count):
        s,q,w,strict=stages[0]
        cells=[sorted([2*(s*t+h) for t in pair]) for pair,h in zip(box,q)]
        edges=[sorted([2*(s*t+q[i+1]-q[i]) for t in pair]) for i,pair in enumerate(steps)]
        allpaths=dbm.initial(cells,edges)
        L=[-allpaths[-1][i]//2 for i in range(len(box))]
        U=[allpaths[i][-1]//2 for i in range(len(box))]
        for p in sorted({L[a],U[a],(L[a]+U[a])//2}):
            tested+=1
            d=dbm.constrain(allpaths,a,len(box),2*p)
            d=dbm.constrain(d,len(box),a,-2*p)
            for _ in range(a):
                d=dbm.drop(d)
            states={d}
            stage=(1,[0]*len(box),w,strict)
            for b in range(a,H+1):
                next_states={dbm.drop(z) for d in states
                             for hit,z in dbm.branches(d,b,stage) if not hit}
                criterion=min(p,min(U[a:b+1]))>=min(L[b+1:b+1+w])+int(not strict)
                assert bool(next_states)==criterion
                if next_states:
                    states=next_states
                    continue
                # No continuation avoids b. Union the exact feasible x_b
                # intervals, checking connectedness and all endpoint flags.
                ranges=sorted((-d[-1][0],d[0][-1]) for d in states)
                lo,hi=ranges[0]
                for l,h in ranges[1:]:
                    assert l<=hi+1
                    hi=max(hi,h)
                if b==a:
                    assert lo==hi==2*p
                else:
                    positive+=1
                    assert lo==2*max(L[b],p+sum(edge[0] for edge in edges[a:b]))
                    assert hi==min(2*U[b],2*min(p,min(U[a:b]))-int(not strict))
                    open_ends+=hi%2
                break
            else:
                avoided+=1
    return dict(planted_cases=count,pins=tested,missing=avoided,delayed=positive,
                immediate=tested-avoided-positive,open_exit_upper=open_ends)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    print(json.dumps(dict(geometry=play_and_windows(),endpoint=pinned(3000),
                          mismatches=0),sort_keys=True,indent=2))
