"""Exact boundary examples and numerical challenge around decision cutoffs."""
from analyze import run,specification
from decimal import Decimal as D,getcontext
from pathlib import Path
import csv,gzip,subprocess,tempfile,sys,math,collections
import analyze
cases=[
[10,50000,0,20000,53000,0], # strict threshold equals ceiling
[10,50000,0,20000,130000,1,1,53000],
[10,50000,0,20000,130000,1,2,53000],
[10,50000,0,20000,130000,1,6,53000], # lower sum exceeds total
[10,50000,0,20000,130000,1,1,55000],
[10,50000,0,50000,50000,0], # all constant
[10,50000,0,20000,130000,2,2,47000,3,48000], # reversed
[10,50000,0,20000,130000,1,1,60000], # one bin uses all, others positive
[10,50000,0,20000,130000,0]]
results=run(cases)
assert [r[:2] for r in results]==[[0,0],[0,0],[0,1],[-1,-1],[1,4],[0,0],[-1,-1],[-1,-1],[0,5]]
for i in (0,1,5):assert results[i][3:5]==[0,0]
assert abs(results[4][3]-10**-.5)<1e-14
assert abs(results[8][4]-.9995)<1e-14
print('synthetic cases',len(results))
# Guard all model-incompatible records and any objective within .0001 of half.
todo=[]
for panel,source in [('within','sample'),('daily','days')]:
    with open(source+'.csv') as f:
        raw={(r['site'],r['stamp']):r for r in csv.DictReader(f)}
    with gzip.open(panel+'.csv.gz','rt') as f:
        mins=collections.defaultdict(lambda:1)
        for row in csv.DictReader(f):
            if row['inf']:
                gap=min(abs(float(row[k])-.5) for k in ['inf','sup','c05','c1','c15'])
                mins[row['mode']]=min(mins[row['mode']],gap)
                if gap>.0001:continue
            r=raw[row['site'],row['stamp']].copy()
            for k in list(r):
                if k.startswith('p') or k=='eq':r[k]=float(r[k]) if k=='eq' and panel=='daily' else int(r[k])
            todo.append(specification(r,row['mode']))
        print(panel,dict(mins))
todo.extend(cases)
old=run(todo)
with tempfile.TemporaryDirectory() as d:
    code=Path('solve.cpp').read_text().replace('using R=long double;', '''#include <quadmath.h>
using R=__float128;
ostream& operator<<(ostream& o,R v){return o<<(long double)v;}''')
    code=code.replace('1e-15L','1e-28Q').replace('powl','powq').replace('fabsl','fabsq')
    for c in ['10.','.3','10000.']:code=code.replace(c+'L',c+'Q')
    analyze.exe=d+'/quad'
    subprocess.run(['g++','-x','c++','-std=gnu++17','-O3','-','-lquadmath','-o',analyze.exe],input=code,text=True,check=True)
    new=run(todo)
    for p,q in zip(old,new):
        assert p[:3]==q[:3] and max(abs(a-b) for a,b in zip(p[3:8],q[3:8]))<1e-11,(p,q)
    print('binary128 matched',len(new))
# Recompute the closest real threshold and rounding calls in decimal arithmetic.
getcontext().prec=50
with open('days.csv') as f:
    days={(r['site'],r['stamp']):float(r['eq']) for r in csv.DictReader(f)}
near=collections.defaultdict(list)
with gzip.open('levels.csv.gz','rt') as f:
    for r in csv.DictReader(f):
        key=r['site'],r['stamp'][:8]
        if key not in days or r['stamp'][8:] in ['0000','2355']: continue
        v=int(r['Leq100'])
        near[key].append(v)
gaps=[]
for key,vals in near.items():
    e=days[key]
    if min(min(abs(e+300-v) for v in vals),abs(e%10-5),abs(e%100-50))>.001:continue
    exact=1000*(sum(10**(D(v)/1000) for v in vals)/286).log10()
    assert abs(float(exact)-e)<1e-9
    gaps.append(min(min(abs(exact+300-v) for v in vals),abs(exact%10-5),abs(exact%100-50)))
print('near threshold or rounding windows',len(gaps),'closest cdb',min(gaps))
assert min(gaps)>0
