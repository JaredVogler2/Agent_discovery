"""Independent FHWA reconstruction and earliest-deadline matching."""
from collections import defaultdict,Counter
from fractions import Fraction as F
import csv,gzip

def key(r):return r['state'],int(r['era']),int(r['id'])
def intervals(rows,era):
    if any(r['copies']!='1' or not r['deck'].isdigit() for r in rows):return
    for k in ('built','material','length','rebuilt','type','surface'):
        if len({r[k] for r in rows})!=1:return
    born=rows[0]['built']
    if not born.isdigit() or not 1800<=int(born)<=era:return
    dates=[]
    for i,r in enumerate(rows):
        s=r['routine']
        if not s.isdigit() or len(s)!=4:return
        y=2000+int(s[2:])
        if not (1<=int(s[:2])<=12 and era+i-4<=y<=era+i):return
        dates.append(12*y+int(s[:2])-1)
    fix=rows[0]['rebuilt']
    if fix.isdigit() and int(fix)>=dates[0]//12:return
    d=[int(r['deck']) for r in rows]
    if d!=sorted(d,reverse=True) or dates!=sorted(dates) or dates[0]==dates[-1]:return
    if len(set(zip(dates,d)))!=len(set(dates)):return
    obs=list(dict.fromkeys(zip(dates,d)))
    def bounds(group):
        lo=max(t for t,v in group if v>=5)-dates[0]+1
        hi=min([t-dates[0] for t,v in group if v<5]+[61])
        return min(61,lo),hi
    return bounds(obs)+bounds(list(zip(dates[::2],d[::2])))+bounds(obs[::2]+[obs[-1]])

def distance(a,b):
    # Match only when a record expires. Earlier matching can harm future options.
    total=len(a)*len(b)
    counts=[Counter(a),Counter(b)]
    active=[Counter(),Counter()]
    matched=0
    for month in range(1,62):
        for j in (0,1):
            for (l,h),n in counts[j].items():
                if l==month:active[j][h]+=n*len((b,a)[j])
        for j in (0,1):
            x,y=active[j],active[1-j]
            for k in range(month,62):
                amount=min(x[month],y[k])
                x[month]-=amount
                y[k]-=amount
                matched+=amount
    return F(total-matched,total)

groups=defaultdict(list)
with gzip.open('panel.csv.gz','rt') as f:
    for r in csv.DictReader(f):groups[key(r)].append(r)
actual={}
for k,rows in groups.items():
    rows.sort(key=lambda r:int(r['offset']))
    assert len(rows)==7
    result=intervals(rows,k[1])
    if result:actual[k]=result
with open('intervals.csv') as f:
    reported={key(r):tuple(int(r[h]) for h in list(r)[3:]) for r in csv.DictReader(f)}
print('screened',len(groups),'retained',len(actual))
assert actual==reported,(len(reported),sorted(actual.keys()^reported.keys())[:5])
for state in ('OH','PA'):
    for i in (0,2,4):
        a,b=([v[i:i+2] for (s,e,j),v in actual.items() if s==state and e==era] for era in (2012,2019))
        print(state,i,len(a),len(b),distance(a,b),float(distance(a,b)))

