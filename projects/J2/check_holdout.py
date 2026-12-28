"""Independent post-result check of reference differences and coverage for 2025."""
import csv
from collections import defaultdict
from itertools import pairwise

by_site=defaultdict(dict)
with open('holdout/categories.csv') as f:
    for site,day,codes in list(csv.reader(f))[1:]:
        assert day.startswith('2025-') and len(codes)==240
        assert day not in by_site[site]
        by_site[site][day]=codes
assert len(by_site)==4 and all(len(t)==365 for t in by_site.values())
for hourly in (False,True):
    span=10 if hourly else 240
    fn='holdout_hourly_results.csv' if hourly else 'holdout_results.csv'
    with open(fn) as f:
        check={(r['A'],r['B'],r['design']):r for r in csv.DictReader(f)}
    for a,b in pairwise(sorted(by_site)):
        x,y=by_site[a],by_site[b]
        grid=[(x[d][i:i+span],y[d][i:i+span])
              for d in x for i in range(0,240,span)
              if '?' not in x[d][i:i+span]+y[d][i:i+span]]
        for design,threshold in zip(('primary','strict','minus50','plus50'),'2314'):
            diff=[0]*10
            for u,v in grid:
                for j,(l,r) in enumerate(zip(u,v)):
                    diff[j%10]+=(l>=threshold)-(r>=threshold)
            ref=sum(diff)
            rep=check.pop((a,b,design))
            assert int(rep['eligible'])==(len(grid)*span*100>=95*365*240)
            assert int(rep['diff_tenths'])==ref
            assert list(map(int,rep['diff_hours'].split()))==diff
            assert list(map(int,rep['reversal_minutes'].split()))==[
                6*i for i,v in enumerate(diff) if v*ref<0]
    assert not check
print('2025 day and hour results matched on all 24 rows')
