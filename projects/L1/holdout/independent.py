"""Use the primary reviewer's separate decoder with combined input windows."""
from pathlib import Path
import csv,gzip,runpy,shutil,tempfile

with tempfile.TemporaryDirectory() as folder:
    tmp=Path(folder)
    with gzip.open(tmp/'raw.csv.gz','wt') as out:
        with gzip.open('../raw.csv.gz','rt') as f:
            out.write(next(f))
            out.writelines(row for row in f if row.startswith(('02-05,','05-06,')))
        with gzip.open('raw.csv.gz','rt') as f:
            next(f)
            shutil.copyfileobj(f,out)
    script=tmp/'review_check.py'
    shutil.copy('../review_check.py',script)
    m=runpy.run_path(str(script))
    table={(r['week'],r['kind'],r['node'],int(r['shift'])):r for r in csv.DictReader(open('trials.csv'))}
    matched=0
    for w in m['windows'][2:]:
        for kind in ('raw','coarse'):
            for i,(x,s) in enumerate(m['cases']):
                ref=table[w,kind,x or 'null',s]
                v=m['assess'](w,i,'clean' if kind=='raw' else 'coarse')
                assert tuple(v[:4])==tuple(int(ref[t]) for t in ('J','J1','L','L1'))
                matched+=1
    assert matched==len(table)==492
    print('Matched',matched,'cases')
