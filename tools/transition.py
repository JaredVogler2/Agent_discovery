"""Update a single assignment and record the reason locally. Commit separately."""
import csv
from datetime import datetime, timezone
from pathlib import Path
from sys import argv
import runpy

def change(key,status,owner,evidence,action,reason,blocker=''):
    with open('queue.csv') as f:
        rows=list(csv.DictReader(f))
    route=next(r for r in rows if r['id']==key)
    before=route['status']
    if owner and any(r['owner']==owner and r!=route for r in rows):
        raise ValueError('Owner already assigned')
    if not Path(evidence).is_file():
        raise FileNotFoundError(evidence)
    route.update(status=status,owner=owner,evidence=evidence,next_action=action,blocker=blocker)
    rows.sort(key=lambda r:0 if r['owner'] else 1 if r['status']=='reserve' else 2)
    with open('queue.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        for j,r in enumerate(rows,1):
            r['rank']=j if r['owner'] or r['status']=='reserve' else ''
            w.writerow(r)
    runpy.run_path('tools/check_queue.py')
    with open('LOG.md','a') as f:
        date=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
        print(f'- {date} • {key} {before} → {status}. {reason}',file=f)

if __name__=='__main__':
    change(*argv[1:])
