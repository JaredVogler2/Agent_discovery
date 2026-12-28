# J2 independent review • 2026-12-28 UTC

For the primary assessment I read only the protocol, metadata, classified six-minute archive and label definitions. After reporting coverage failure I read the secondary protocol and derived the hourly results from the same categories before looking at any other outputs. This was a separate AI review within the same model family. The snapshot contains one 240-character record per station per UTC day, including leap day. Reconstructing the thresholds from the supplied metadata gives residuals (threshold minus formula) of +0.32, +0.28, −0.12 and −0.36 mm in station order. All satisfy the 2 mm check.

|Adjacent pair|Complete matched days in 2022, 2023, 2024|Complete matched hours in 2022, 2023, 2024|
|---|---|---|
|The Battery and Sandy Hook|285, 272, 299|8604, 8379, 8587|
|Sandy Hook and Atlantic City|269, 310, 300|8576, 8641, 8566|
|Atlantic City and Cape May|212, 228, 299|7650, 7526, 8508|
|95% minimum|347, 347, 348|8322, 8322, 8345|

**No pair-year qualifies for the primary comparison.** Even the highest coverage is only 310/365. The registered six-case minimum fails. The existence or absence of ranking reversals therefore remains unresolved in the primary design.

## Complete-hour sensitivity

Seven pair-years pass. The last pair in 2022 and 2023 fails. At the published thresholds, 11 of 70 common-origin comparisons strictly reverse the reference ranking across five pair-years. Four tie. None of the seven on-the-hour comparisons reverses, so that prediction fails. The Battery minus Sandy Hook in 2024 has reference difference −2.4 h but +5 h at minute 36, the largest absolute error of 7.4 h. Among all nine pair-years, switching from complete days to complete hours at the original thresholds changes one reference tie to a negative difference (The Battery and Sandy Hook in 2023, from 0 to −0.4 h), with no strictly opposite signs. With both thresholds lowered 50 mm the same sites in 2024 switch from +0.1 to −2.3 h.

|Eligible schedule comparison|Strict reversals|Hourly ties|Pair-years affected by reversal|Maximum difference error in h|
|---|---:|---:|---:|---:|
|Strictly above, shared origin|10/70|6|5|7.9|
|−50 mm, shared origin|8/70|3|4|5.5|
|+50 mm, shared origin|4/70|4|2|5.4|
|At least threshold, independent origins|96/700|53|5|9.4|

There are 2,340, 1,086, 726 and 19,424 invalid ticks out of 263,040 per station. Missing just one tick excludes a whole day under the primary design. Invalid readings might cluster with storms or instrument problems. I cannot determine the cause from a single invalid marker, nor independently audit upstream flags and numeric conversions. The exploratory schedule results concern partial calendars only. The adaptive coverage change and reused observations preclude treating this as an independent replication or a rescue of the primary analysis.

For each consecutive positive run of length 10a+b, each origin counts a or a+1 positives, exactly a if b=0. The largest deviation from its contribution a+b/10 is 0.9. Summing proves the bound, and partitioning positions by residue proves the mean identity. Both passed on all 32,766 positive-length binary words through length 14 and every matched station-year series under all four definitions, including excluded pair-years. The synthetic example reverses as expected.

Run from this directory via `sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3`.

~~~python
from itertools import groupby,product
from datetime import date,timedelta
from collections import Counter
import csv

def profile(word):
    phase=[word[j::10].count("1") for j in range(10)]
    ticks=word.count("1")
    run_count=sum(c=="1" for c,g in groupby(word))
    assert sum(phase)==ticks
    assert max(abs(10*h-ticks) for h in phase)<=9*run_count
    return ticks,phase

for n in range(1,15):
    for i in range(2**n):
        profile(format(i,f"0{n}b"))
a,b=map(profile,("1000000000","0110000000"))
assert a[0]<b[0] and a[1][0]>b[1][0]

stations=[]
for r in csv.DictReader(open('metadata.csv')):
    d=100*(int(r['threshold_mm'])-int(r['MHHW_mm'])-500)-4*int(r['GT_mm'])
    assert abs(d)<=200
    stations.append(r['station'])
assert stations==['8518750','8531680','8534720','8536110']
grid={}
for row in csv.DictReader(open('snapshot/categories.csv')):
    key=(row['station'],date.fromisoformat(row['utc_day']))
    s=row['codes']
    assert key not in grid and len(s)==240 and set(s)<=set('01234?')
    grid[key]=s
assert len(grid)==4384

totals=Counter()
for pair in range(3):
    u,v=stations[pair:pair+2]
    for y in range(2022,2025):
        n=(date(y+1,1,1)-date(y,1,1)).days
        days=[date(y,1,1)+timedelta(days=i) for i in range(n)]
        daily=[d for d in days if '?' not in grid[u,d]+grid[v,d]]
        def codes(st,width):
            return [grid[st,d][i:i+width] for d in days for i in range(0,240,width)]
        hourly=[(x,y) for x,y in zip(codes(u,10),codes(v,10)) if '?' not in x+y]
        print('daily',pair,y,len(daily),'of',n)
        assert len(daily)*100<95*n
        n*=24
        print(pair,y,len(hourly),'of',n)
        eligible=len(hourly)*100>=95*n
        totals["eligible"]+=eligible
        for level in '2314':
            def get(chunks):
                return profile(''.join('1' if c>=level else '0'
                                       for part in chunks for c in part))
            dayref=[get(grid[st,d] for d in daily)[0] for st in (u,v)]
            (a,p),(b,q)=map(get,zip(*hourly))
            assert sum(l-r for l,r in zip(p,q))==a-b
            if level=='2' or (dayref[0]-dayref[1])*(a-b)<=0: print("comparison",pair,y,level,dayref,a,b)
            if not eligible:continue
            for kind,origin in [('common',zip(p,q)),('free',product(p,q))]:
                if kind=='free' and level!='2':continue
                diffs=[l-r for l,r in origin]
                key=level,kind
                rev=[j for j,z in enumerate(diffs) if z*(a-b)<0]
                totals[key,'cases']+=1
                totals[key,'rev']+=len(rev)
                totals[key,'affected']+=int(bool(rev))
                totals[key,'ties']+=diffs.count(0)
                totals[key,'zero']+=int(0 in rev)
                totals[key,'max_tenths']=max(totals[key,'max_tenths'],max(abs(10*z-a+b) for z in diffs))
                if kind=='common' and (level=='2' or rev):
                    print(level,a,b,a-b,diffs,rev)
print(totals)
for st in stations:
    days=[s for (a,d),s in grid.items() if st==a]
    print(st, sum(v.count('?') for v in days), len(days)*240, sum('?' not in v for v in days))
~~~
