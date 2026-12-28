"""Sum exact hidden Markov path weights for all 4^8 label records."""
from terminal import pval,score,F
from math import lcm
from collections import Counter
import csv

def records(name):
    def emission(e):
        b=e/(1+e)
        a=1-(1-b)**2 if name=='saturated' else 2*e/(1+2*e)
        return [(1-a)*(1-b),a*(1-b),b*(1-a),a*b]
    probs=[emission(e) for e in [F(0),F(1,4),F(1)]]
    scale=lcm(*(x.denominator for row in probs for x in row))
    weights=[[int(x*scale) for x in row] for row in probs]
    def step(pattern,state):
        if len(pattern)==8:
            yield pattern,sum(state)
            return
        z=sum(state)
        if name=='fixed':nxt=[0,0,12*z]
        elif name=='iid':nxt=[4*z]*3
        else:nxt=[9*v+z for v in state]
        for label in range(4):
            dest=tuple(x*w[label] for x,w in zip(nxt,weights))
            if any(dest):yield from step(pattern+(label,),dest)
    return 3*(12*scale)**8,step((),(1,1,1))

if __name__=='__main__':
    rows=[]
    for name in ['markov','iid','fixed','saturated']:
        denom,stream=records(name)
        prob=[Counter(),Counter()]
        mass=0
        gamma=F(4,3) if name=='saturated' else F(1)
        for pattern,w in stream:
            mass+=w
            A=[j for j,v in enumerate(pattern) if v&1]
            B=[j for j,v in enumerate(pattern) if v&2]
            if not A or not B:continue
            for span,c in enumerate(prob):
                c['both']+=w
                c['A_first']+=w*int(max(A)+span<max(B))
                c['B_first']+=w*int(max(B)+span<max(A))
                n,b,k,m=score([(i,i+span) for i in range(8)],pattern)
                c['informative']+=w*int(0<b<n)
                c['count']+=w*int(pval(n,b,k)<=F(1,20))
                c['plain']+=w*int(pval(n,b,m)<=F(1,20))
                c['robust']+=w*int(pval(n,b,m,gamma)<=F(1,20))
        assert mass==denom
        for span,c in enumerate(prob):
            q=dict(model=name,span=span,gamma=gamma,
                   **{k:F(v,c['both'] if k in ['A_first','B_first'] else denom) for k,v in c.items()})
            assert q['robust']<=F(1,20)
            rows.append(q)
            print(name,span,' '.join(f'{k}={float(q[k]):.7f}' for k in c))
    with open('simulation.csv','w') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
