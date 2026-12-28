"""Direct integer assignment search. No LP solver required."""
from itertools import product
from model import feasible,cost
def cases(t):
    for V in product(range(3),repeat=t+1):
        quotas = {}
        for W in product(*(range(a+1) for a in V[:-1])):
            for slack in range(3):
                L=tuple(max(0,V[i]-V[i+1]-W[i]-(slack if i==0 else 0)) for i in range(t))
                quotas.setdefault(L,[]).append((W,slack))
        for fields in product([(h,b,u) for h in range(3) for b in range(h+1) for u in range(h+1)],repeat=t):
            H,B,u=zip(*fields)
            options=[[(x,y) for y in range(min(b,V[i+1])+1)
                      for x in range(min(h-y,V[i])+1)] for i,(h,b,_) in enumerate(fields)]
            # Consider every x,y. For each feasible assignment the most
            # available unmatched hires are capped by remaining demand.
            choices=[]
            for a in product(*options):
                x,y=zip(*a)
                exits=tuple(x[i]+(y[i-1] if i else 0) for i in range(t))
                if any(m>v for m,v in zip(exits,V)): continue
                missing=[h-l-r for h,l,r in zip(H,x,y)]
                choices.append((exits,sum(missing),sum(min(m,z) for m,z in zip(missing,u))))
            base = cost(H,V,(0,)+B,(0,)*t)
            local = cost(H,V,(0,)+B,u)
            for L,configs in quotas.items():
                ok=[(a,d) for exits,a,d in choices if all(m>=l for m,l in zip(exits,L))]
                for W,slack in configs:
                    assert feasible(H,V,(slack,)+B,W)==bool(ok),(H,V,B,u,L,W,slack)
                if ok:
                    for U in range(sum(u)+1):
                        brute=min(a-min(U,d) for a,d in ok)
                        assert brute==max(local,base-U),(H,V,B,u,L,U,brute,local,base)
                yield len(configs),bool(ok),sum(u)+1
for t in range(1,4):
    tested=collapsed=valid=budgets=0
    for count,ok,n in cases(t):
        tested+=count
        collapsed+=1
        if ok:
            valid+=1
            budgets+=n
    print('T',t,'feasibility',tested,'collapsed',collapsed,'valid',valid,'budget checks',budgets)
