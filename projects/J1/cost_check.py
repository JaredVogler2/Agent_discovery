"""Independent integer optimization of boundary switches, from stored histograms."""
import csv
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from collections import Counter,defaultdict

def costs(row):
    base=Counter()
    possible=Counter()
    for cell in row['stored_histogram'].split():
        x,n=map(int,cell.split('='))
        j=(x+5)//10
        base[j]+=n
        if x%10==5:
            possible[j]+=n
    if not base:return {}
    bins=sorted(set(base)|{j-1 for j in possible})
    # Variables are counts moved one bin down, one per occupied boundary.
    cols=list(possible) or [0]
    limits=np.array([possible[j] for j in cols])
    initial=np.array([base[b] for b in bins])
    transfer=np.array([[int(j-1==b)-int(j==b) for j in cols] for b in bins])
    result={}
    for i,b in enumerate(bins):
        if base[b]+possible[b+1]<max(base[j]-possible[j] for j in bins):continue
        rhs=initial[i]-initial-(np.arange(len(bins))<i)
        sol=milp(np.ones(len(cols)),integrality=1,bounds=Bounds(0,limits),
                 constraints=LinearConstraint(transfer-transfer[i],-np.inf,rhs),
                 options={'mip_rel_gap':0})
        if sol.status==2: continue
        assert sol.success
        rounded=np.rint(sol.x).astype(int)
        assert np.all((rounded>=0)&(rounded<=limits))
        assert (initial+transfer@rounded).argmax()==i
        assert abs(rounded.sum()-sol.fun)<1e-6
        result[b]=int(rounded.sum())
    assert set(result)==set(map(int,row['support'].split()))
    return result

panel=defaultdict(dict)
for row in csv.DictReader(open('histograms.csv')):
    panel[row['sequence'],row['subset']][int(row['week'])]=costs(row)
with open('independent_costs.csv','w') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['sequence','subset','difference_tenths','flips'])
    for key,weeks in panel.items():
        ans={}
        for a,c in weeks[1].items():
            for b,d in weeks[2].items():
                ans[a-b]=min(c+d,ans.get(a-b,c+d))
        for j in sorted(ans):w.writerow([*key,j,ans[j]])

eligible={(r['sequence'],r['subset']) for r in csv.DictReader(open('differences.csv')) if r['eligible']=='1'}
def read(path):
    with open(path) as f:
        rows=list(csv.reader(f))[1:]
        d={tuple(r[:3]):int(r[3]) for r in rows if tuple(r[:2]) in eligible}
        assert len(d)==sum(tuple(r[:2]) in eligible for r in rows)
        return d
computed=read('independent_costs.csv')
assert computed==read('costs.csv')
print('matched eligible differences',len(computed))
