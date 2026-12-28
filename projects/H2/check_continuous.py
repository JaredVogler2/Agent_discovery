"""Independent rational duration-vertex enumeration for asymmetric caps."""
from fractions import Fraction as F
from itertools import product, accumulate
from capacity import continuous
import csv

designs = [((1,2,1),(2,1,3),(1,3,2)), ((2,1,2,1),(1,2,2,3),(2,3,1,1))]
eff = [(F(1),F(1)),(F(9,10),F(10,9)),(F(19,20),F(20,19))]


def reference(T,C,D,A,a,b):
    # h charge duration and k discharge duration, respectively.
    n = len(T)
    extremes = []
    for t,c,d,x in zip(T,C,D,A):
        pure = max(F(x,c),F(0)), max(F(-x,d),F(0))
        filled = F(d*t+x,c+d), F(c*t-x,c+d)
        extremes.append({pure,filled})
    vertices = set()
    for free in ([None] if a == b else range(n)):
        choices = [e if i!=free else [(0,0)] for i,e in enumerate(extremes)]
        for durations in product(*choices):
            residual = sum(a*c*h-b*d*k for c,d,(h,k) in zip(C,D,durations))
            if free is None:
                if not residual:
                    vertices.add(durations)
                continue
            f = free
            h = (residual+b*A[f])/((b-a)*C[f])
            k = (C[f]*h-A[f])/D[f]
            if h>=0 and k>=0 and h+k<=T[f]:
                vertices.add(durations[:f]+((h,k),)+durations[f+1:])
    if not vertices:
        return None,None
    best = edge = 0
    for durations in vertices:
        intervals = [(a*c*h,-b*d*k) for c,d,(h,k) in zip(C,D,durations)]
        for order in product((1,-1),repeat=n):
            state = list(accumulate((v for pair,j in zip(intervals,order) for v in pair[::j]),initial=0))
            assert state[-1]==0
            best = max(best,max(state)-min(state))
            edge = max(edge,max(state[::2])-min(state[::2]))
    return best,edge


if __name__ == '__main__':
    witness = None
    with open('continuous.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['design','a','b','A','vertex_range','vertex_edges','formula'])
        for idx,(T,C,D) in enumerate(designs,1):
            for a,b in eff:
                total=feasible=wrong=err=0
                for A in product(*(range(-t*d,t*c+1) for t,c,d in zip(T,C,D))):
                    direct,endpoint=reference(T,C,D,A,a,b)
                    formula=continuous(T,A,C,D,a,b)
                    total+=1
                    w.writerow((idx,a,b,' '.join(map(str,A)),direct,endpoint,formula))
                    if (direct is None)!=(formula is None):
                        wrong+=1
                    elif direct is not None:
                        feasible+=1
                        err=max(err,abs(direct-formula))
                        if a<b and direct>endpoint and witness is None:
                            witness=idx,a,b,A,direct,endpoint
                print(idx,a,b,total,feasible,wrong,err)
                assert not wrong and not err
    print('Example',witness)
    assert witness is not None
