"""Integer common-budget decisions on unequal intervals. See exact-plan.md."""
from collections import Counter
from itertools import combinations, product
import csv,json
from apply import read_ranges,verify
import z3,cvc5
from cvc5 import Kind

def cut_bounds(domains,edges,q,d,rule):
    """Outer bounds when all other values can be observed exactly."""
    out=[]
    for i,(l,h) in enumerate(domains):
        k=min(q,h-l+1)
        neighbours=[domains[y if x==i else x] for x,y in edges if i in (x,y)]
        def forward(left,right,others):
            ends=[left]
            for p in range(k):
                cap=right+1
                for a,b in others:
                    for alpha,beta in ([(d,d)] if rule=='p' else [(d,0),(0,d)]):
                        y=max(a,ends[-1]+alpha)
                        if y<=b:cap=min(cap,y+beta)
                ends.append(min(cap,right+1-(k-1-p)))
            return ends
        ub=forward(l,h,neighbours)
        lb=[1-v for v in reversed(forward(-h,-l,[(-b,-a) for a,b in neighbours]))]
        out.append(list(zip(lb,ub)))
    return out

def zsolve(domains,edges,q,d,rule,timeout):
    bounds=cut_bounds(domains,edges,q,d,rule)
    forms=[]
    cuts=[]
    for i,series in enumerate(bounds):
        current=[]
        for j,(a,b) in enumerate(series):
            if a>b:return 'unsat',None
            name=f'x{i}_{j}'
            forms.extend([f'(declare-const {name} Int)',f'(assert (<= {a} {name}))',f'(assert (<= {name} {b}))'])
            if j:forms.append(f'(assert (< {current[-1]} {name}))')
            current.append(name)
        cuts.append(current)
    for x,y in edges:
        for i,j in product(range(len(cuts[x])-1),range(len(cuts[y])-1)):
            for t,u in ([(d,d)] if rule=='p' else [(d,0),(0,d)]):
                if bounds[x][i+1][1]-bounds[y][j][0]<=t or bounds[y][j+1][1]-bounds[x][i][0]<=u:continue
                forms.append(f'(assert (or (<= (- {cuts[x][i+1]} {cuts[y][j]}) {t}) (<= (- {cuts[y][j+1]} {cuts[x][i]}) {u})))')
    s=z3.SolverFor('QF_IDL')
    s.set(timeout=timeout*1000)
    s.from_string('\n'.join(forms))
    status=str(s.check())
    if status!='sat':return status,None
    m=s.model()
    return status,[[m.eval(z3.Int(a)).as_long() for a in row] for row in cuts]

def csolve(domains,edges,q,d,rule,timeout):
    """Independently use inclusive final values, without initial outer bounds."""
    s=cvc5.Solver()
    s.setLogic('QF_LIA')
    s.setOption('tlimit-per',str(1000*timeout))
    s.setOption('produce-models','true')
    I=s.mkInteger
    op=s.mkTerm
    books=[]
    tighter=cut_bounds(domains,edges,q,d,rule) if timeout>10 else None
    for i,(lo,hi) in enumerate(domains):
        k=min(q,hi-lo+1)
        first=I(lo)
        blocks=[]
        for j in range(k):
            final=I(hi) if j==k-1 else s.mkConst(s.getIntegerSort(),f'v{i}_{j}')
            s.assertFormula(op(Kind.LEQ,first,final))
            if tighter:
                a,b=tighter[i][j+1]
                s.assertFormula(op(Kind.GEQ,final,I(a-1)))
                s.assertFormula(op(Kind.LEQ,final,I(b-1)))
            blocks.append((first,final))
            first=op(Kind.ADD,final,I(1))
        books.append(blocks)
    for x,y in edges:
        for (a,b),(c,e) in product(books[x],books[y]):
            positive=op(Kind.GEQ,b,op(Kind.ADD,c,I(d)))
            negative=op(Kind.GEQ,e,op(Kind.ADD,a,I(d)))
            if rule=='p':
                s.assertFormula(op(Kind.NOT,op(Kind.AND,positive,negative)))
            else:
                s.assertFormula(op(Kind.IMPLIES,positive,op(Kind.GT,a,e)))
                s.assertFormula(op(Kind.IMPLIES,negative,op(Kind.GT,c,b)))
    status=str(s.checkSat()).split()[0]
    if status!='sat':return status,None
    return status,[[lo]+[int(str(s.getValue(b)))+1 for a,b in book] for (lo,_),book in zip(domains,books)]

def confirm(domains,edges,q,d,rule,timeout=10):
    args=domains,edges,q,d,rule,timeout
    z,solution=zsolve(*args)
    other='-'
    if z!='sat':
        other,candidate=csolve(*args)
        assert not (z=='unsat' and other=='sat'),args
        if other=='sat':solution=candidate
    if solution:
        cells=[]
        for series,(lo,hi) in zip(solution,domains):
            assert series[0]==lo and series[-1]==hi+1 and len(series)<=q+1
            assert all(a<b for a,b in zip(series,series[1:]))
            cells.append([(a,b-1) for a,b in zip(series,series[1:])])
        certificate=verify(cells,edges,d)
        assert rule=='p' or certificate
        return True,z,other,solution
    if z==other=='unsat':return False,z,other,None
    return None,z,other,None

def tiny():
    count=Counter()
    for row in csv.DictReader(open('unequal.csv')):
        a,b,c,e,d,p,t=map(int,row.values())
        for kind,minimum in [('p',p),('c',t)]:
            for q in range(max(1,minimum-1),minimum+1):
                result,z,v,_=confirm([(a,b),(c,e)],[(0,1)],q,d,kind)
                assert result==(q==minimum),(row,kind,result)
                count[kind,result]+=1
    print('small',count,flush=True)

def field():
    ranges=read_ranges()
    rows=list(csv.DictReader(open('ice.csv')))
    stats=Counter()
    checks=Counter()
    with open('replay.jsonl','w') as log,open('replay.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow('index rule initial_lo initial_hi final_lo final_hi'.split())
        for i,row in enumerate(rows):
            graph=row['graph']
            edges=list(combinations(range(4),2)) if graph=='complete' else [(0,1),(1,2),(2,3)]
            domains=ranges[row['hemisphere'],int(row['month']),int(row['delta'])]
            d=int(row['d'])
            for kind in 'pc':
                a,b=int(row[kind+'_lo']),int(row[kind+'_hi'])
                lo,hi=a,b
                for bit in range(a,b):
                    for seconds in [10,60]:
                        result,z,c,sol=confirm(domains,edges,2**bit,d,kind,seconds)
                        checks[z,c]+=1
                        log.write(json.dumps([i,kind,bit,seconds,z,c,sol],separators=(',',':'))+'\n')
                        log.flush()
                        if result is not None:break
                        print('unresolved',i,kind,bit,seconds,z,c,flush=True)
                    if result is True:
                        hi=bit
                        break
                    if result is False:lo=bit+1
                assert lo<=hi
                if lo==hi:stats[kind,'tight']+=1
                if hi<b:stats[kind,'better']+=1
                out.writerow([i,kind,a,b,lo,hi])
    print('solver results',checks)
    print('summary',stats)
if __name__=='__main__':
    tiny()
    field()
