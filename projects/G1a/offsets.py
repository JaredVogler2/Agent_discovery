"""Enumerate monthly visit origins. All sampled means use exact arithmetic."""
from field import centroid,midpoint,endpoints,source_choices,shift,save
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
import csv

boxes=defaultdict(Counter)
for year,*r in list(csv.reader(open('date_counts.csv')))[1:]:
    boxes[int(year)][tuple(map(int,r[:4]))]+=int(r[4])
corners={}
origin={'early':1,'late':16}
for row in csv.DictReader(open('shifts.csv')):
    if row['old'] in origin:
        corners[int(row['old_year']),origin[row['old']],origin[row['new']]]=row

origins=range(1,17)
panel={}
for year,hist in boxes.items():
    if sum(hist.values())<50:continue
    counts=[0]*92
    daily=Counter()
    for b,n in hist.items():
        a,z=midpoint(b)
        daily[a,z]+=n
        for t in range(a,z+1):counts[t]+=n
    panel[year]={}
    for j in range(17):
        visits=range(92) if not j else [m+j-1+d for m in (0,30,61) for d in (0,7,14)]
        weights=[int(t in visits)*(30 if t<30 else 31) if j else 1 for t in range(92)]
        value=centroid(daily,visits,weights)
        total=sum(n*w for n,w in zip(counts,weights))
        assert value==(F(sum(t*n*w for t,(n,w) in enumerate(zip(counts,weights))),total) if total else None)
        panel[year][j]=value,endpoints(source_choices(hist,weights))
def contrast(y,i,j):
    a,s=panel[y][i]
    b,t=panel[y+1][j]
    return (b-a if None not in (a,b) else None),shift(s,t)
rows=[]
by=defaultdict(Counter)
hits=[]
for y in sorted(panel):
    if y+1 not in panel:continue
    v,s=contrast(y,0,0)
    for i,j in product(origins,repeat=2):
        w,t=contrast(y,i,j)
        rev=int(w is not None and v*w<0)
        robust=int(t is not None and ((s[0]>0 and t[1]<0) or (s[1]<0 and t[0]>0)))
        if (y,i,j) in corners:
            old=corners[y,i,j]
            assert (v,w,*s,*t)==tuple(F(old[k]) for k in 'reference weighted source_min source_max weighted_min weighted_max'.split())
            assert (rev,robust)==(int(old['reverse']),int(old['persistent']))
            continue
        by[i==j].update(total=1,undefined=int(w is None or t is None),reverse=rev,robust=robust)
        if robust:hits.append((y,i,j))
        rows.append((y,y+1,i,j,v,w,*s,*(t or ('','')),rev,robust))
assert len(corners)==40 and len(rows)==2520
save('offsets.csv','year next start1 start2 full sampled full_lo full_hi sampled_lo sampled_hi reverse robust',rows)
print('same',by[True],'different',by[False])
print('robust by start year',Counter(y for y,i,j in hits))
print('minimum offset',min((abs(i-j) for y,i,j in hits),default=None))
print('interior',sum(1<i<16 and 1<j<16 for y,i,j in hits),'other year',sum(y!=2005 for y,i,j in hits))

# Fixed 2005–06 comparison, including known corners for orientation.
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 456" width="620" height="456">',
     '<rect width="620" height="456" fill="white"/>',
     '<g font-family="sans-serif" fill="#183343" font-size="12">']
def label(x,y,s,size=12):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}">{s}</text>')
label(18,25,'2005 to 2006   /   Flowering shift by monthly visit schedule',18)
label(62,54,'First visit in 2006 (day of month)')
label(402,103,'First visit in 2005',14)
label(402,122,'runs down the rows.')
colors=['#e6edf0','#efb75d','#086964']
for idx,title in enumerate(['No midpoint reversal','Midpoint reversal only','Robust reversal']):
    y=163+idx*29
    svg.append(f'<rect x="402" y="{y-12}" width="16" height="16" fill="{colors[idx]}"/>')
    label(427,y,title)
label(402,272,'Outlined corners show')
label(402,290,'the original schedules.')
label(402,338,'At row 12, column 11,')
label(402,356,'one day of offset suffices.')
for i in origins:
    label(24,96+21*(i-1),str(i))
    label(49+21*(i-1),75,str(i))
for y,z,i,j,*rest in rows:
    if y!=2005:continue
    color=colors[sum(rest[-2:])]
    svg.append(f'<rect x="{45+21*(j-1)}" y="{82+21*(i-1)}" width="20" height="20" fill="{color}"/>')
for (y,i,j),row in corners.items():
    if y==2005:
        color=colors[int(row['reverse'])+int(row['persistent'])]
        svg.append(f'<rect x="{46+21*(j-1)}" y="{83+21*(i-1)}" width="18" height="18" fill="{color}" stroke="#183343" stroke-width="2"/>')
svg.append('</g></svg>')
open('offsets.svg','w').write('\n'.join(svg)+'\n')
