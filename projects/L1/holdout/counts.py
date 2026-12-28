"""Reuse original count-vote comparator and summarize the new trials."""
from pathlib import Path
import sys,csv
from fetch import WEEKS
sys.path.insert(0,'..')
import study
study.HOME=Path.cwd()
study.WEEKS=study.WEEKS[:2]+WEEKS
import audit

rows=list(csv.DictReader(open('weekly.csv')))
for kind in ('raw','coarse'):
    for null in ('0','1'):
        group=[r for r in rows if r['kind']==kind and r['null']==null]
        assert len(group)==6
        print(kind,'null' if int(null) else 'slip',
              {k:sum(int(r[k]) for r in group) for k in 'J L C J1 L1 C1'.split()})
        if not int(null):
            print('robust count minus joint after omissions',
                  [sum(int(r['C1'])-int(r['J1']) for r in group if r['week']!=w) for w in WEEKS])
