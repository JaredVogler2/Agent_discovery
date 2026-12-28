"""Compare independently computed rounded percentages."""
import csv
def read(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))
primary=[r for r in read('summary') if r['start']=='2016' and r['end']=='2025']
observed={r['code']:list(map(int,[r[k] for k in ['joint','individual','hires','stress10','denom10']])) for r in primary}
errs=[]
for row in open('direct.txt').read().splitlines()[:-1]:
    code,*actual=row.split()
    j,i,h,s,d=observed[code]
    errs.extend(abs(100*x-float(a)) for x,a in zip([j/h,i/h,(j-i)/h,s/d],actual,strict=True))
assert len(errs)==80 and max(errs)<5.01e-6
print(len(errs),'direct values within 0.00000501 percentage points')
normalized={(r['code'],r['period']):float(r['sharp_pct']) for r in read('stress')}
errs=[]
for row in open('normalized.txt'):
    code,*actual=row.split()
    errs.extend(abs(normalized[code,p]-float(a)) for p,a in zip(['full','early','shock','late','omission'],actual,strict=True))
assert len(errs)==100 and max(errs)<5.01e-8
print(len(errs),'LP values within 0.0000000501 percentage points')
