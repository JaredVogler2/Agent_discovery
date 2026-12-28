"""Independent numerical review of O1, primary uncertainty boxes."""
import csv,gzip,sys
from itertools import combinations,groupby
from collections import Counter,defaultdict
from datetime import datetime
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,kron,hstack

def events(start):
    by_id=defaultdict(list)
    with gzip.open('raw.csv.gz','rt') as f:
        for r in csv.DictReader(f):
            if not start<=int(r['SEASON'])<start+4:continue
            if r['BASIN']!='WP' or r['TRACK_TYPE'].upper()!='MAIN':continue
            t=datetime.fromisoformat(r['ISO_TIME'])
            if t.minute or t.second or t.hour%6:continue
            by_id[r['SID']].append((t,r))
    for sid,obs in sorted(by_id.items()):
        count=Counter(t for t,r in obs)
        good=[]
        for t,r in sorted(obs,key=lambda p:p[0]):
            if count[t]!=1 or r['USA_AGENCY'].upper()!='JTWC_WP':continue
            if len(r['IFLAG'])<2 or not set(r['IFLAG'][:2])<=set('OIV'):continue
            if r['TOKYO_GRADE'] not in {'3','4','5'}:continue
            if not r['USA_LAT'] or not r['TOKYO_LAT']:continue
            x,y=sorted(map(float,[r['USA_LAT'],r['TOKYO_LAT']]))
            good.append((t,x-.05,y+.05))
        runs=[list(block) for _,block in groupby(enumerate(good),
              key=lambda p:(p[1][0]-datetime(1900,1,1)).total_seconds()-21600*p[0])]
        chosen=max(runs,key=len,default=[])
        if len(chosen)>=9:yield sid,[v for i,v in chosen]

def solve(mat,box):
    cost=np.zeros(mat.shape[1])
    cost[-1]=1
    extra=mat.shape[1]-1-len(box)
    opt=linprog(cost,mat,np.zeros(mat.shape[0]),bounds=box+[(None,None)]*extra+[(0,None)])
    assert opt.success,opt.message
    return opt.fun

def audit(rows):
    n=len(rows)
    box=[(a,b) for t,a,b in rows]
    J=T=0
    for i,j,k in combinations(range(n),3):
        a,b,c=box[i],box[j],box[k]
        lo=(c[0]-b[1])/(k-j)-(b[1]-a[0])/(j-i)
        hi=(c[1]-b[0])/(k-j)-(b[0]-a[1])/(j-i)
        v=2*max(0,lo,-hi)/(k-i)
        T=max(T,v)
        if k-i==2:J=max(J,v)
    D=np.diff(np.eye(n),axis=0)
    D2=np.diff(D,axis=0)
    E=solve(np.column_stack([np.vstack([D2,-D2]),-np.ones(2*(n-2))]),box)
    r=csr_matrix(np.hstack([D,-(np.eye(n)[1:]+np.eye(n)[:-1])/2]))
    d=csr_matrix(np.hstack([np.zeros_like(D),D]))
    grid=np.arange(-32,33)/32
    x=np.tile(grid,2)[:,None]
    signs=np.repeat([4,-4],len(grid))[:,None]
    mat=hstack([kron(r,signs)+kron(d,2*x),csr_matrix(-np.tile(1+x*x,(n-1,1)))])
    low=solve(mat,box)
    assert J<=T+1e-6 and T<=E+1e-6 and E<=low+1e-6
    return J,T,E,low,low*(1+1/4096)

if __name__=='__main__':
    start=int(sys.argv[1])
    assert start in (2016,2020)
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(['sid','first','n','J','T','E','lower','upper'])
    for sid,rows in events(start):
        out.writerow([sid,rows[0][0],len(rows),*audit(rows)])

