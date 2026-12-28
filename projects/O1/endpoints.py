"""Exploratory exact equality certificates for previously open comparisons."""
import csv, gzip, json
from collections import defaultdict
from fractions import Fraction as Q
from panel import S,box
from solver import matrices,linprog,np,triples,integrate,second

M=64
BOUND=Q(1,5)

def reconstruct(A,x,bounds,tol):
    # Scale the integrated constraints by 2M² to make every coefficient integral.
    free=[]
    for j,(l,h) in enumerate(bounds):
        if abs(x[j]-float(l))<tol:x[j]=l
        elif abs(x[j]-float(h))<tol:x[j]=h
        else:free.append(j)
    values=[Q(float(w)).limit_denominator(10**7) if not isinstance(w,Q) else w for w in x]
    loc={j:i for i,j in enumerate(free)}
    rows=[]
    for i in range(A.shape[0]):
        row=[Q(0)]*(len(loc)+1)
        for k in range(A.indptr[i],A.indptr[i+1]):
            j=A.indices[k]
            a=A.data[k]*2*M*M
            assert int(a)==a
            if j in loc:row[loc[j]]=Q(int(a))
            else:row[-1]-=int(a)*values[j]
        rows.append(row)
    pivot=[]
    for j in range(len(free)):
        p=len(pivot)
        i=next((i for i in range(p,len(rows)) if rows[i][j]),None)
        if i is None:continue
        rows[p],rows[i]=rows[i],rows[p]
        rows[p]=[w/rows[p][j] for w in rows[p]]
        for i in range(len(rows)):
            if p!=i and rows[i][j]:
                rows[i]=[a-rows[i][j]*b for a,b in zip(rows[i],rows[p])]
        pivot.append(j)
    if any(row[-1] for row in rows[len(pivot):]):return None
    for j,row in zip(pivot,rows):
        values[free[j]]=row[-1]-sum(row[k]*values[t] for k,t in enumerate(free) if k!=j)
    if all(l<=v<=h for (l,h),v in zip(bounds,values,strict=True)):return values
    return None

def verify(x,u,boxes):
    assert len(u)==M*(len(x)-1)
    assert all(Q(l,S)<=p<=Q(h,S) for p,(l,h) in zip(x,boxes,strict=True))
    assert max(map(abs,u))<=BOUND
    assert integrate(u,M)==[v*(2*M*M) for v in second(x)]

def witness(boxes):
    n=len(boxes)
    _,A,_,q=matrices(n,M)
    A=A[:,:-1].tocsr()
    bounds=[(Q(l,S),Q(h,S)) for l,h in boxes]+[(-BOUND,BOUND)]*q
    for direction in [0,1,-1]:
        res=linprog(np.full(n+q,direction),A_eq=A,b_eq=np.zeros(n-2),
                    bounds=bounds,method='highs-ds',options={'primal_feasibility_tolerance':1e-9})
        if not res.success:continue
        for tol in [1e-8,1e-10,1e-6]:
            v=reconstruct(A,res.x.tolist(),bounds,tol)
            if v:
                x,u=v[:n],v[n:]
                verify(x,u,boxes)
                return dict(x=list(map(str,x)),u=list(map(str,u)))
    return None

def main():
    for d in [20,-20,0,21]:
        centers=[i*i*d*S//200 for i in range(9)]
        err=0 if d else S//10
        boxes=[(z-err,z+err) for z in centers]
        ok=witness(boxes) is not None
        assert ok==(triples(boxes)[1]<=BOUND)==(abs(d)<=20)
        print('control',d,'/100',ok)
    rows=[]
    for tag in ['development','reserved']:
        panel=defaultdict(list)
        for r in csv.DictReader(open(tag+'_panel.csv')):
            panel[r['sid']].append(tuple(int(Q(r[k])*S) for k in ('tokyo','jtwc')))
        for r in csv.DictReader(open(tag+'_results.csv')):
            if r['threshold']!='open':continue
            sid,k=r['sid'],r['case']
            boxes=[box(x,y,k) for x,y in panel[sid]]
            assert triples(boxes)[1]==BOUND
            w=witness(boxes)
            print(tag,sid,k,'equality' if w else 'open',flush=True)
            rows.append(dict(block=tag,sid=sid,case=k,witness=w))
    assert len(rows)==21
    with open('endpoints.jsonl.gz','wb') as f:
        f.write(gzip.compress((''.join(json.dumps(x,separators=(',',':'))+'\n' for x in rows)).encode(),mtime=0))

if __name__=='__main__':main()
