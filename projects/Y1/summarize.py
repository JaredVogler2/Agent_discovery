"""Display primary finite-census summaries, overlap and level deletion diagnostics."""
import csv
from collections import Counter
from statistics import median

entries={}
with open('quartets.csv') as f:
    for r in csv.DictReader(f):
        entries[r['mode'],r['depths']]=r
        if r['possible']:
            assert r['possible']==r['forced']==r['possible_lb']==r['forced_lb']
for mode in ('six','pooled'):
    data=[r for (m,_),r in entries.items() if m==mode]
    print(mode,Counter(r['original'] for r in data))
    data=[r for r in data if r['possible']]
    for sign in ('all','BC','CB'):
        cohort=[r for r in data if sign=='all' or r['original']==sign]
        if cohort:
            print(sign,len(cohort))
            for label,z in [('edits',[int(r['forced']) for r in cohort]),
                            ('share',[int(r['forced'])/int(r['total']) for r in cohort])]:
                print(label,*(f'{x:.7g}' for x in [min(z),median(z),max(z)]))
    for i in range(1,11):
        z=[int(r['forced']) for r in data if str(i) not in r['depths'].split('-')]
        print('omit',i,len(z),median(z) if z else '-')
print('overlap',Counter((r['original'],entries['pooled',d]['original'])
                        for (m,d),r in entries.items() if m=='six'))
print('paired margin difference (pooled minus six)',Counter(int(entries['pooled',d]['forced'])-int(r['forced'])
      for (m,d),r in entries.items() if m=='six' and r['forced'] and entries['pooled',d]['forced']))
with open('classifications.csv') as f:
    classes={(r['coding'],r['flags'],r['depths']):r['status'] for r in csv.DictReader(f)}
for m in ['six','pooled','five','three']:
    print(m,'withhold depth 10 only',Counter((v,classes[m,'101',d]) for (k,g,d),v in classes.items()
                                          if k==m and g=='111'))
    for mask in ['101','111']:
        if m in ('six','pooled'):
            assert all(r['original']==classes[k,'111',d] for (k,d),r in entries.items() if k==m)
# Post hoc decomposition of status gains with depth 10 Biscuit withheld.
from fractions import Fraction
for mode in ('six','pooled'):
    gained=Counter()
    for (m,flag,d),v in classes.items():
        if m!=mode or flag!='111' or v==classes[m,'101',d]:
            continue
        a,j,k,l=map(int,d.split('-'))
        assert a==10 and v=='none'
        gained[j]+=1
    print(mode,'new by next depth',sorted(gained.items()))
with open('Nelson.csv') as f:
    freqs={int(r[1]):[Fraction(int(x),sum(map(int,r[-6:]))) for x in r[-6:]] for r in list(csv.reader(f))[1:]}
for j in (9,8):
    for k in range(1,j):
        for middle,t in [(10,2),(j,0),(k,1)]:
            assert freqs[middle][t]<min(freqs[i][t] for i in {10,j,k}-{middle})
