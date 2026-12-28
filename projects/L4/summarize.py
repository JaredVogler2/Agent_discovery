"""Panel totals, geographic sensitivity, and withholding checks."""
import csv,gzip
from collections import defaultdict
with gzip.open('days.csv.gz','rt') as f:
    data=list(csv.DictReader(f))
sites=sorted({r['site'] for r in data})
groups=defaultdict(list)
for r in data:
    groups[r['k'],r['c']].append(r)
out=[]
for (k,c),panel in groups.items():
    for scope in ['all','untied']+sites+['omit_'+s for s in sites]:
        records=[r for r in panel if scope in ('all',r['site']) or
                 (scope=='untied' and r['tie']=='0') or
                 (scope.startswith('omit_') and scope[5:]!=r['site'])]
        stats=dict(k=k,c=c,scope=scope,n=len(records))
        for key in ['tie','change','large','turn']:
            stats[key]=sum(int(r[key]) for r in records)
        for key in ['change','large']:
            stats[key+'_turn']=sum(int(r[key])*int(r['turn']) for r in records)
        for model in ['cap','fixed']:
            def tally(key,letter):
                return sum(r[model+'_'+key]==letter for r in records)
            possible=tally('base','Y')
            stats[model+'_possible']=possible
            for method in ['mode','oracle']:
                stats[model+'_'+method]=sum(r[model+'_base']=='Y' and r[model+'_'+method]=='N' for r in records)
            for key in ['base','mode','oracle']:
                stats[model+'_'+key+'_boundary']=tally(key,'B')
        out.append(stats)
        if scope in ['all','untied']:
            print(k,c,scope,*(stats[key] for key in list(stats)[3:]))
    omit=[r for r in out if r['k']==k and r['c']==c and r['scope'].startswith('omit_')]
    for a,b in [('change','n'),('cap_mode','cap_possible'),('fixed_mode','fixed_possible')]:
        fractions=[round(100*r[a]/r[b],4) for r in omit if r[b]]
        print(a,'omit one range (%)',min(fractions),max(fractions))
with open('summary.csv','w') as f:
    w=csv.DictWriter(f,list(out[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(out)
