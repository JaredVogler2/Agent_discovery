"""Validate queue integrity from repository root. CPython 3.12, stdlib."""
import csv
from collections import Counter
from pathlib import Path

with open('queue.csv') as f:
    rows = list(csv.DictReader(f))
assert len({r['id'] for r in rows}) == len(rows)
owners = [r['owner'] for r in rows if r['owner']]
assert len(set(owners)) == len(owners) <= 10
ranks = sorted(int(r['rank']) for r in rows if r['rank'])
assert ranks == list(range(1,len(ranks)+1))
for r in rows:
    assert r['next_action'] and r['question'] and Path(r['evidence']).is_file(), r
    scores = list(map(int,r['score'].split('/')))
    assert len(scores)==4 and min(scores)>0 and max(scores)<=5
    assert bool(r['owner']) == (r['status'] in {'testing','review','scouting','analysis','drafting'}), r
    if r['owner']:
        assert Path('projects',r['id']).is_dir()
print(dict(Counter(r['status'] for r in rows)))
