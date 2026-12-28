"""Replay fixed 2024 training windows and substitute only six test windows."""
import csv,sys
from pathlib import Path
from fetch import WEEKS
sys.path.insert(0,'..')
import study
original=study.read()
study.HOME=Path.cwd()
study.WEEKS=study.WEEKS[:2]+WEEKS
new=study.read()
assert set(new)==set(WEEKS)
for w in study.WEEKS[:2]:new[w]=original[w]
study.read=lambda:new
study.run()
assert Path('training.csv').read_bytes()==Path('../training.csv').read_bytes()
fixed=[r for r in csv.DictReader(open('training.csv')) if int(r['fixed'])]
assert len(fixed)==51 and len({r[k] for r in fixed for k in ('a','b')})==20

rows=list(csv.DictReader(open('trials.csv')))
def score(part):
    return [len(part)]+[sum(int(r[k]) for r in part) for k in ('J','L','J1','L1')]+[
        sum(r[k]=='abstain' for r in part) for k in ('joint','local')]
print('kind subset n joint local joint_robust local_robust joint_abstain local_abstain')
for kind in ('raw','coarse'):
    slips=[r for r in rows if r['kind']==kind and int(r['shift'])]
    nulls=[r for r in rows if r['kind']==kind and not int(r['shift'])]
    assert len(slips)==240 and len(nulls)==6
    print(kind,'null',*score(nulls))
    print(kind,'all',*score(slips))
    print(kind,'visible3',*score([r for r in slips if int(r['visible'])>=3]))
    for w in WEEKS:
        kept=[int(r['kept']) for r in nulls if r['week']==w]
        if kind=='raw':assert len(kept)==1 and kept[0]>0
        print(kind,'without-'+w,*score([r for r in slips if r['week']!=w]))
