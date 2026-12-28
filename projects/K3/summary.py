"""Counts by day, direction bin, and omission of one day."""
import csv,sys
from collections import defaultdict

def summarize(phase):
    with open(phase+'.csv') as f: rows=list(csv.DictReader(f))
    days=sorted({r['day'] for r in rows})
    buckets=defaultdict(list)
    for r in rows:
        day=r['day']
        for split in ['all',day,r['bin']]+['omit'+d for d in days if d!=day]:
            buckets[r['perturb'],r['score'],r['decoder'],split].append(r)
            if r['perturb'] in ('lat','lon'):
                buckets['gradients',r['score'],r['decoder'],split].append(r)
    with open(phase+'_summary.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('perturb score decoder split hits injected false_calls null qualified_correct qualified total'.split())
        for key,items in sorted(buckets.items()):
            true=[r for r in items if r['injection']!='none']
            null=[r for r in items if r['injection']=='none']
            good=[r for r in items if r['qualified']=='1']
            assert len(true)==24*len(null)
            hits=sum(r['injection']==r['call'] for r in true)
            alarms=sum(r['call']!='none' for r in null)
            cert=sum(r['injection']==r['call'] for r in good)
            w.writerow([*key,hits,len(true),alarms,len(null),cert,len(good),len(items)])
            if key[-1]=='all':
                print(*key[:3],hits,len(true),alarms,len(null),cert,len(good),len(items))
if __name__=='__main__':
    summarize(sys.argv[1])
