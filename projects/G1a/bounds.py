"""Sharp ratio extrema over independent interval choices."""
from fractions import Fraction as F
from itertools import accumulate


def moments(weights):
    denominator=list(accumulate(weights,initial=0))
    numerator=list(accumulate((j*w for j,w in enumerate(weights)),initial=0))
    def pair(i,j):
        return numerator[j+1]-numerator[i],denominator[j+1]-denominator[i]
    return pair


def source_choices(boxes,weights):
    pair=moments(weights)
    for (a,b,c,d),n in boxes.items():
        yield n,sorted({pair(i,j) for i in range(a,b+1) for j in range(c,d+1)})


def endpoints(choices):
    """Return None if a zero denominator is attainable."""
    rows=list(choices)
    if all((0,0) in options for n,options in rows):
        return None
    def optimize(direction):
        p,q=0,1
        while True:
            P=Q=0
            for n,options in rows:
                r,s=direction(options,key=lambda z:z[0]*q-z[1]*p)
                P+=n*r
                Q+=n*s
            assert Q>0
            if p*Q==q*P:
                return F(P,Q)
            p,q=P,Q
    return optimize(min),optimize(max)


def visit_bounds(visit_counts,visits,length):
    """Only the masked histogram, visit dates and calendar length."""
    pair=moments([1]*length)
    cuts=(-1,)+tuple(visits)+(length,)
    choices=[]
    for (start,end),n in visit_counts.items():
        if start<0:
            options=[pair(i,j) for a,b in zip(cuts,cuts[1:])
                     for i in range(a+1,b) for j in range(i,b)]
        else:
            a=cuts[cuts.index(start)-1]
            b=cuts[cuts.index(end)+1]
            options=[pair(i,j) for i in range(a+1,start+1) for j in range(end,b)]
        assert options
        choices.append((n,options))
    tight=endpoints(choices)
    active={t:sum(n for (x,y),n in visit_counts.items() if x<=t<=y) for t in visits}
    P=sum(t*n for t,n in active.items())
    Q=sum(active.values())
    missing=[t for t in range(length) if t not in active]
    N=sum(visit_counts.values())

    def free(order,op):
        # For fixed optional mass fill the earliest or latest days first.
        p,q=P,Q
        candidates=[F(p,q)] if q else []
        for t in order:
            p+=t*N
            q+=N
            candidates.append(F(p,q))
        return op(candidates)
    return tight,(free(missing,min),free(reversed(missing),max))


def shift(old,new):
    if old is None or new is None:
        return None
    return new[0]-old[1],new[1]-old[0]
