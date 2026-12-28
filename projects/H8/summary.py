"""Registered comparisons. Rates below are fractions unless marked as counts."""
import csv

def read(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))

def rate(r,c):
    return int(r[c])/int(r['samples'])

d=read('direct')
print('Direct cases',len(d),'phases',256*len(d),'mismatch,invalid,near',
      [sum(int(r[k]) for r in d) for k in ('mismatch','invalid','near')])
grid=read('window')
print('Minimum distance to margin cutoff',min(float(r['closest']) for r in grid))
for res,R in [(1,i) for i in [8,32,128,512,2048]]+[(2,2048)]:
    group=[r for r in grid if int(r['R'])==R and int(r['resolution'])==res and r['case']!='irrational']
    print(res,R,end=' ')
    for col in ('model','frozen'):
        print(col,max((abs(rate(r,k)-float(r[col])),r['case'],r['tau']) for r in group for k in ('lower','upper')),end=' ')
    print('blur max width',max(rate(r,'upper')-rate(r,'blur_lower') for r in group))

def key(r):
    return r['case'],r['tau']

doubled={key(r):r for r in grid if r['resolution']=='2'}
for R in [32,128,2048]:
    rows=[r for r in read('finite') if int(r['R'])==R]
    print(R,len(rows))
    for method in ('inner','blur'):
        print('max width',method,max((float(r['outer_hi'])-float(r[method+'_lo']),key(r)) for r in rows))
    if R==2048:
        for name,c in [('inner','lower'),('outer','upper'),('blur','blur_lower')]:
            def err(r):
                q=rate(doubled[key(r)],c)
                return max(0,float(r[name+'_lo'])-q,q-float(r[name+'_hi']))
            print('largest doubled-grid distance',name,max((err(r),key(r)) for r in rows))
