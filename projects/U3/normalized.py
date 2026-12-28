"""Linear fractional stress checks by normalized demand and snapshot allocation."""
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from collections import defaultdict
import csv
groups=defaultdict(list)
for r in csv.DictReader(open('inputs/panel.csv')):
    groups[r['code']].append((int(r['stock'])/1000,int(r['hires'])/1000))

def ratio(panel,months):
    # variables are reciprocal hire total (thousands), then monthly
    # normalized hires, fills from previous stock, fills from end stock.
    terms=[]
    shares=defaultdict(list)
    n=1+3*len(months)
    cost=[0]*n
    eq=[0]*n
    for j,t in enumerate(months):
        h=panel[t][1]
        d=1+3*j
        l,r=d+1,d+2
        eq[d]=1
        cost[d]=.9
        cost[l]=cost[r]=-1
        terms.extend([[(0,.9*h-.5),(d,-1)],[(0,-1.1*h-.5),(d,1)],
                      [(l,1),(r,1),(d,-.9)]])
        shares[t-1].append((l,1))
        shares[t].append((r,1))
    for i,edges in shares.items():
        terms.append(edges+[(0,-1.1*panel[i][0]-.5)])
    rows,cols,values=zip(*[(i,c,v) for i,row in enumerate(terms) for c,v in row])
    matrix=coo_matrix((values,(rows,cols)),shape=(len(terms),n))
    sol=linprog(cost,matrix,[0]*len(terms),[eq],[1],
                options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    assert sol.success
    return abs(sol.fun)*100

before=list(range(1,49))
middle=list(range(49,73))
after=list(range(73,121))
for code,panel in sorted(groups.items()):
    print(code,*(format(ratio(panel,m),'.7f') for m in
                 [before+middle+after,before,middle,after,before+after]))

# Check every entry after independent optimization.
with open('stress.csv') as f:
    target={(r['code'],r['period']):float(r['sharp_pct']) for r in csv.DictReader(f)}
assert len(target)==100
for code,panel in groups.items():
    for period,months in zip(['full','early','shock','late','omission'],
                             [before+middle+after,before,middle,after,before+after]):
        assert abs(target[code,period]-ratio(panel,months))<1e-7
