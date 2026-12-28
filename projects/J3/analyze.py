"""Exact comparisons. All losses and signs use a common integer scale."""
import csv, gzip, io, math
from collections import Counter, defaultdict
from itertools import combinations, product
from fractions import Fraction
from extract import carriers, fields

def panels():
    detailed, primary = defaultdict(dict), defaultdict(dict)
    checks = Counter()
    with gzip.open('cells.csv.gz','rt') as f:
        rows=csv.reader(f)
        assert next(rows)==fields
        for m,o,d,c,b,*counts in rows:
            counts=tuple(map(int,counts))
            ocount,ccount,s,u,l=counts
            assert min(counts)>=0 and s<=min(u,180*ocount) and 15*l<=s
            checks[int(m),0]+=ocount
            checks[int(m),1]+=ccount
            k=(o+'-'+d,int(m))
            if int(b)>=0:
                assert c not in detailed[*k,int(b)]
                detailed[*k,int(b)][c]=counts
            old=primary[k].get(c,(0,)*5)
            primary[k][c]=tuple(x+y for x,y in zip(old,counts))
    totals=Counter()
    for row in csv.DictReader(open('audit.csv')):
        for i,t in enumerate(['completed','cancelled']):
            assert checks[int(row['month']),i]==int(row[t])
        totals.update({k:int(v) for k,v in row.items() if k!='month'})
    print('audit',dict(totals))
    for label,table,nmin,omin in [('primary',primary,20,10),('band',detailed,5,3)]:
        panels=defaultdict(list)
        for key,cell in sorted(table.items()):
            eligible=[c for c in carriers if c in cell and sum(cell[c][:2])>=nmin and cell[c][0]>=omin]
            for x,y in combinations(eligible,2):
                panels[x+'-'+y].append((*key[:2],cell[x],cell[y]))
        yield label,panels

def score(cell,scale):
    o,c,s,u,l=cell
    assert scale%o==scale%(o+c)==0
    d=scale//o
    e=scale//(o+c)
    return s*d,s*e,c*e,u*d,(u+360*c)*e,l*d,(l+c)*e

def bounds(base,inter,slope):
    lo,hi=sorted((inter+180*slope,inter+720*slope))
    return lo,hi,min(3*base,5*base),max(3*base,5*base),min(3*lo,5*lo),max(3*hi,5*hi)

def synthetic():
    profiles=[score((*i,0,0),6) for i in product([1,2],[0,1],[0,30])]
    diffs=[tuple(x-y for x,y in zip(a[:3],b)) for a,b in product(profiles,repeat=2)]
    def direct(t):
        d,a,b=t
        return [(a+b*p,w*d,w*(a+b*p)) for p,w in product([180,720],[3,5])]
    for a,b in product(diffs,repeat=2):
        seen=[tuple(i+j for i,j in zip(x,y)) for x,y in product(direct(a),direct(b))]
        truth=tuple(v for c in zip(*seen) for v in [min(c),max(c)])
        assert truth==tuple(x+y for x,y in zip(bounds(*a),bounds(*b)))
    print('synthetic enumeration passed',len(diffs)**2)

def sign(x):
    return (x>0)-(x<0)

def opposite(a,b):
    return int(sign(a)*sign(b)<0)

def fixed_sign(lo,hi):
    return sign(lo) if sign(lo)==sign(hi) else 0

def mean(x,d):
    return format(float(Fraction(x,d)),'.10g')

def evaluate(pair,rows,route='',omit=None):
    scale=math.lcm(*(k for _,_,x,y in rows for c in (x,y) for k in (c[0],sum(c[:2]))))
    parts=[]
    groups=defaultdict(Counter)
    for r,m,x,y in rows:
        values=tuple(i-j for i,j in zip(score(x,scale),score(y,scale)))
        parts.append((*values,*bounds(*values[:3])))
        for key in [('month',m),('route',r)]:
            groups[key].update(n=1,base=values[0],loss=values[1]+360*values[2])
    base,a,b,u,v,f,g,lo,hi,blo,bhi,wlo,whi=map(sum,zip(*parts))
    n=len(rows)
    d=scale*n
    loss=a+360*b
    nr=len(set(t[0] for t in rows))
    nm=len(set(t[1] for t in rows))
    eligible=int(n>=100 and nr>=10 and nm==12)
    result=dict(pair=pair,route=route,n=n,routes=nr,months=nm,panel_ok=eligible,
                scheduled_x=sum(sum(x[:2]) for _,_,x,_ in rows),
                scheduled_y=sum(sum(y[:2]) for _,_,_,y in rows))
    for name,z in zip('baseline intercept slope loss360 unc_base unc_loss fail_base fail_loss penalty_low penalty_high weight_base_low weight_base_high weight_loss_low weight_loss_high'.split(),
                      (base,a,b,loss,u,v,f,g,lo,hi,blo,bhi,wlo,whi)):
        result[name]=mean(z,d*4 if name.startswith('weight') else d)
    result.update(cross=mean(-a,b) if b else 'flat',interior=opposite(a+180*b,a+720*b),
                  endpoint_tie=int(0 in (a+180*b,a+720*b)),
                  reversal=opposite(base,loss),tie=int(0 in (base,loss)),
                  unc_rev=opposite(u,v),unc_tie=int(0 in (u,v)),
                  fail_rev=opposite(f,g),fail_tie=int(0 in (f,g)),
                  penalty_robust=opposite(base,fixed_sign(lo,hi)),
                  robust=opposite(fixed_sign(blo,bhi),fixed_sign(wlo,whi)))
    if omit is not None:
        for kind in ['route','month']:
            passed=0
            for (k,label),t in groups.items():
                if k!=kind:continue
                denom=(n-t['n'])*scale
                if not denom:continue
                p=base-t['base']
                q=loss-t['loss']
                persists=int(sign(p)==sign(base) and sign(q)==sign(loss) and opposite(p,q))
                passed+=persists
                omit.append(dict(pair=pair,kind=k,label=label,left=n-t['n'],
                                 baseline=mean(p,denom),loss360=mean(q,denom),persists=persists))
            result['pass_'+kind]=passed
        result['stable']=int(result['pass_month']==nm and result['pass_route']==nr)
    return result

def save(path,table):
    with open(path+'.csv','w') as out:
        w=csv.DictWriter(out,fieldnames=list(table[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(table)

def report(label,table):
    counts='interior endpoint_tie reversal tie stable unc_rev unc_tie fail_rev fail_tie penalty_robust robust'.split()
    print(label,len(table),{k:sum(t[k] for t in table) for k in counts if k in table[0]})
    if label!='routes':
        for t in table:
            if t['reversal']:print(*(t[k] for k in 'pair n baseline loss360 cross stable'.split()))

def main():
    synthetic()
    reversals={}
    for label,pan in panels():
        table,omit,routes=[],[],[]
        for x,y in combinations(carriers,2):
            pair=x+'-'+y
            rows=pan[pair]
            if not rows:
                table.append(dict(pair=pair,n=0,panel_ok=0))
                continue
            result=evaluate(pair,rows,omit=omit)
            table.append(result)
            if label=='primary':
                grouped=defaultdict(list)
                for row in rows:grouped[row[0]].append(row)
                for r,data in grouped.items():
                    if len(data)>=9:
                        item=evaluate(pair,data,r)
                        item['panel_ok']=result['panel_ok']
                        routes.append(item)
        save(label,table)
        save(label+'_omit',omit)
        qualified=[t for t in table if t['panel_ok']]
        report(label,qualified)
        reversals[label]={t['pair'] for t in qualified if t['reversal']}
        if routes:
            save('routes',routes)
            report('routes',routes)
    print('overlap',sorted(set.intersection(*reversals.values())))

if __name__=='__main__':main()
