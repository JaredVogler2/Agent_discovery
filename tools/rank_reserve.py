"""Sort waiting studies by total score, preserving ties and active assignments."""
import csv
from pathlib import Path
import runpy

def score(row):
    return sum(map(int,row['score'].split('/')))

with open('queue.csv') as f:
    rows=list(csv.DictReader(f))
active=[r for r in rows if r['owner']]
waiting=[r for r in rows if r['status']=='reserve']
rest=[r for r in rows if r not in active and r not in waiting]
ordered=active+sorted(waiting,key=score,reverse=True)+rest
for i,r in enumerate(ordered):
    r['rank']=i+1 if i<len(active)+len(waiting) else ''
with Path('queue.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
    w.writeheader()
    w.writerows(ordered)
runpy.run_path('tools/check_queue.py')
