"""Apply R1 screens and construct inspection-month intervals."""
import csv, gzip
from itertools import groupby
from collections import Counter
from statistics import median

STEPS=['missing','code','date','reverse','conflict','no_repeat_visit','identity','rebuilt','surface','increase','gap','kept']


def groups():
    with gzip.open('panel.csv.gz','rt',newline='') as f:
        for key,g in groupby(csv.DictReader(f),lambda r:(r['state'],int(r['era']))):
            yield key,[list(x) for _,x in groupby(sorted(g,key=lambda r:int(r['id'])),lambda r:r['id'])]


def date(row,year):
    s=row['routine']
    if not s.isdigit() or not 1<=int(s[:2])<=12:
        return
    y=year+(int(s[2:])-year+50)%100-50
    if year-4<=y<=year:
        return 12*y+int(s[:2])


def inspect(rows,mode):
    first=rows[0]
    era=int(first['era'])
    assert len(rows)==7 and all(int(r['offset'])==i for i,r in enumerate(rows))
    if any(r['copies']!='1' for r in rows):
        return 'missing'
    if any(not r['deck'].isdigit() for r in rows):
        return 'code'
    t=[date(r,era+i) for i,r in enumerate(rows)]
    if None in t:
        return 'date'
    y=[int(r['deck']) for r in rows]
    if t!=sorted(t):
        return 'reverse'
    if len(set(zip(t,y)))!=len(set(t)):
        return 'conflict'
    if t[0]==t[-1]:
        return 'no_repeat_visit'
    def changed(*cols):
        return any(r[c]!=first[c] for c in cols for r in rows)
    if (changed('built','material','length') or not first['built'].isdigit()
        or not 1800<=int(first['built'])<=era):
        return 'identity'
    rehab=first['rebuilt']
    if changed('rebuilt') or (rehab.isdigit() and int(rehab)>=(t[0]-1)//12):
        return 'rebuilt'
    if mode!='loose':
        if changed('type','surface'):
            return 'surface'
        if y!=sorted(y,reverse=True):
            return 'increase'
    gaps=[b-a for a,b in zip(t,t[1:]) if b>a]
    if mode=='short' and max(gaps)>30:
        return 'gap'
    return dict(id=first['id'], age=era-int(first['built']), owner=first['owner'],
                material=first['material'], nominal=first['nominal'],lag=12*era+12-t[0],
                repeats=6-len(gaps),gap=median(gaps),months=[a-t[0] for a in t],ratings=y)


def screen(panel,mode='primary'):
    checked=[inspect(rows,mode) for rows in panel]
    records=[r for r in checked if isinstance(r,dict)]
    counts=Counter(r if isinstance(r,str) else 'kept' for r in checked)
    return records,[counts[x] for x in STEPS]


def interval(record,mode='primary'):
    times,scores=record['months'],record['ratings']
    idx=list(range(7))
    if mode=='alternate':
        idx=idx[::2]
    if mode=='visits':
        distinct=[i for i in idx if i==0 or times[i]!=times[i-1]]
        idx=sorted(set(distinct[::2]+distinct[-1:]))
    lo,hi=1,61
    for i in idx:
        if scores[i]<=4:
            hi=times[i]
            break
        lo=times[i]+1
    margin={'month':1,'six':6}.get(mode,0)
    return max(1,min(61,lo-margin)),min(61,hi+margin)


if __name__=='__main__':
    with open('screen.csv','w',newline='') as fs,open('intervals.csv','w',newline='') as fi:
        summary=csv.writer(fs)
        summary.writerow(['state','era','mode','base',*STEPS])
        out=csv.writer(fi)
        out.writerow(['state','era','id','lo','hi','alt_lo','alt_hi','visit_lo','visit_hi'])
        for (state,era),panel in groups():
            for mode in ['primary','loose','short']:
                records,counts=screen(panel,mode)
                summary.writerow([state,era,mode,len(panel),*counts])
                if mode=='primary':
                    for rec in records:
                        out.writerow([state,era,rec['id'],*interval(rec),*interval(rec,'alternate'),*interval(rec,'visits')])
