# G3a independent review • 2026-12-28 UTC

I read only the registered protocol and the categorized yearly series before deriving slope endpoints. My calculation represents possible rainy-day sequences as paths. Append wet sentinels at −1 and year length. Each known wet day must be visited, each masked day may be visited, and all other days are skipped. Keep the smallest and largest attainable maximum gap minus one, by last wet index and count of masked wet days used. Visiting a new wet day takes the maximum with the newly finished dry spell, a monotone update that preserves sufficiency of these two endpoints. Taking extrema over predecessor states therefore gives exact bounds. This uses neither the proposed window algorithm nor binary search. For slopes I used pairwise squared year differences in the denominator with integer coefficient n times year minus sum of years in the numerator. I multiplied by ten for decade units.

The primary fixed-count slope intervals calculated before inspecting either results table were as follows.

|Station suffix|Years|Minimum|Maximum|
|---|---:|---:|---:|
|12839|30|−1622/899|2198/899|
|13960|27|−136675/28123|21395/28123|
|14922|30|−1534/899|2084/899|
|23183|30|−1184/899|10030/899|
|24233|28|−77740/15321|116965/15321|
|94789|30|−2342/899|1328/899|

After unblinding, I checked all 875 annual rows, both wet-offset witnesses per row and all 30 trend rows against those independent calculations, including widths and sign flags. No discrepancies. Six primary intervals cross zero strictly, and conditioning narrows four. The Seattle and JFK primary widths remain unchanged. At Phoenix both endpoint magnitudes decrease, but the sign remains ambiguous.

This verifies the calculations conditional on the categories. I did not independently parse NOAA flags, verify annual wet counts from another source or audit station homogeneity. The experiment deliberately uses oracle counts. It does not establish that incomplete measurement years have equivalent summary information. The single-gap control follows algebraically because the wet count uniquely resolves one binary unknown. A sign-ambiguous interval means that opposite-sign trends are feasible. It does not imply that every real number in that interval is attainable or that the true trend is zero. The five designs applied at six stations are deterministic comparisons, with no population sampling basis.

Run from this directory with the following extraction command.

```bash
sed -n '/^~~~python$/,/^~~~$/p' review.md | sed '1d;$d' | python3
```

~~~python
import csv,calendar
from collections import defaultdict
from fractions import Fraction as F
masks=[range(17,342,36),range(177,187),range(5,354,12),[177],range(17,342,36)]
def endpoints(wet,mask):
    k=len(wet & mask)
    dp={(-1,0):(0,0)}
    for day in sorted(wet | mask | {n}):
        nxt=dp.copy() if day in mask else {}
        for (prev,h),(lo,hi) in dp.items():
            h+=int(day in mask)
            if h>k: continue
            m,M=nxt.get((day,h),(n+1,-1))
            nxt[day,h]=(min(m,max(lo,day-prev-1)),max(M,hi,day-prev-1))
        dp=nxt
    return dp[n,k]
def longest(wet):
    r=[-1]+sorted(wet)+[n]
    return max(b-a-1 for a,b in zip(r,r[1:]))
annual=defaultdict(dict)
for r in csv.DictReader(open('inputs/years.csv')):
    if int(r['excluded_days']):continue
    y=int(r['year']);n=365+calendar.isleap(y)
    assert len(r['categories'])==n
    for z,mask in enumerate(masks):
        wet={i for i,c in enumerate(r['categories']) if int(c)>=(1 if z==4 else 2)}
        s=set(mask)
        annual[r['station'],z][y]=(longest(wet),*endpoints(wet,s),longest(wet|s),longest(wet-s))
trends={}
for key,d in annual.items():
    slopes=[]
    for idx in range(5):
        num=den=0
        for year,v in d.items():
            for earlier,u in d.items():
                if earlier>=year:continue
                den+=(year-earlier)**2
            w=len(d)*year-sum(d)
            a=idx if w>=0 or idx==0 else (idx+1 if idx%2 else idx-1)
            num+=w*v[a]
        slopes.append(F(10*num,den))
    trends[key]=slopes
    if key[1]==0:print(key,len(d),*(str(s) for s in slopes))
designs=['primary','cluster','thirty','single','lower_threshold']
fields=['truth','fixed_min','fixed_max','free_min','free_max']
seen=set()
src={(r['station'],int(r['year'])):r['categories'] for r in csv.DictReader(open('inputs/years.csv'))}
for r in csv.DictReader(open('annual.csv')):
    st,y,z=r['station'],int(r['year']),designs.index(r['design'])
    assert (st,y,z) not in seen
    seen.add((st,y,z))
    v=annual[st,z][y]
    assert tuple(int(r[f]) for f in fields)==v
    n=len(src[st,y]);s=set(masks[z])
    wet={i for i,c in enumerate(src[st,y]) if int(c)>=(1 if z==4 else 2)}
    assert len(wet)==int(r['wet'])
    for side in ('min','max'):
        w=set(map(int,r['wet_offsets_'+side].split()))
        assert w<=s and len(w)==int(r['k'])==len(wet&s)
        assert longest((wet-s)|w)==int(r['fixed_'+side])
assert len(seen)==sum(map(len,annual.values()))
print(len(seen),'annual rows')
for r in csv.DictReader(open('trends.csv')):
    key=r['station'],designs.index(r['design'])
    assert trends.pop(key)==[F(r[f]) for f in fields]
    assert int(r['years'])==len(annual[key])
    for prefix in ['fixed','free']:
        lo,hi=F(r[prefix+'_min']),F(r[prefix+'_max'])
        assert hi-lo==F(r[prefix+'_width'])
        assert int(r[prefix+'_cross'])==(lo<0<hi)
assert not trends
~~~
