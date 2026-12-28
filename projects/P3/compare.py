"""Cross-check the registered investigator LPs with rational cut calculations."""
from cut import F,cases,bounds
import csv

with open('synthetic.csv') as f:
    values={tuple(F(r[k]) for k in ('r1','r2','r3','D_over_A','G_over_A','charge')):r for r in csv.DictReader(f)}
assert len(values)==2232
errors=[]
for i,j,k,d,g,v,h,l,a,b in cases():
    r=values[F(i,4),F(j,4),F(k,4),F(d,10),F(g,10),F(1,2) if v else 1]
    prefix='positive_' if h else ''
    errors.extend(abs(float(r[col])-float(ex)) for col,ex in [(prefix+'low',l),(prefix+'dispatch',a),('high',b)])
print('synthetic',len(errors),max(errors))
assert max(errors)<1e-7

def key(r):return r['year'],r['plant'],r['coupling']
with open('ratings.csv') as f:
    records={key(r):[F(r[k]) for k in 'ADBCRE'] for r in csv.DictReader(f)}
errors=[]
with open('scenarios.csv') as f:
    for row in csv.DictReader(f):
        A,D,B,C,R,E=records[key(row)]
        M=max(B,C,R)
        args=A,D,A*F(row['cap_fraction']),M,C,R,E
        a,b=bounds(*args,0)
        c,_=bounds(*args,M/(2*A))
        for label,x in zip(('low','positive_low','high'),(a,c,b)):
            errors.append(abs(float(row[label])-float(x)))
assert len(errors)==len(records)*9 and max(errors)<1e-7
print('ratings',len(errors),max(errors))

