"""Registered Echinacea activity comparisons."""
import csv
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from prepare import YEARS,VISITS,save,midpoint,observed
from bounds import endpoints,source_choices,visit_bounds,shift

DAYS=92


def centroid(hist,visits,weights):
    num=den=0
    for (i,j),n in hist.items():
        for t in visits:
            if i<=t<=j:
                den+=weights[t]*n
                num+=weights[t]*n*t
    return F(num,den) if den else None


def year_results(boxes,masked):
    daily=Counter()
    for box,n in boxes.items():
        daily[midpoint(box)]+=n
    unit=[1]*DAYS
    full=centroid(daily,range(DAYS),unit)
    source=endpoints(source_choices(boxes,unit))
    assert source[0]<=full<=source[1]
    assert visit_bounds(daily,range(DAYS),DAYS)==((full,full),(full,full))
    out={}
    for name,dates in VISITS.items():
        data=masked[name]
        test=Counter()
        for interval,n in daily.items():
            test[observed(interval,dates)]+=n
        assert test==data
        weights=[(31 if t>=30 else 30) if t in dates else 0 for t in range(DAYS)]
        naive=centroid(data,dates,unit)
        corrected=centroid(data,dates,weights)
        varying=endpoints(source_choices(boxes,weights))
        if varying:
            assert varying[0]<=corrected<=varying[1]
        tight,loose=visit_bounds(data,dates,DAYS)
        assert loose[0]<=tight[0]<=full<=tight[1]<=loose[1]
        out[name]=(full,naive,corrected,source,varying,tight,loose)
    return out


def arr(v):
    for x in v[:3]:
        yield x
    for x in v[3:]:
        yield from (x if x else (None,None))


def changes(x,y):
    return [b-a if a is not None and b is not None else None for a,b in zip(x[:3],y[:3])]+[
             shift(a,b) for a,b in zip(x[3:],y[3:])]


def flags(v):
    full,raw,w,s,wbox,t,l=v
    assert l[0]<=t[0]<=full<=t[1]<=l[1]
    return dict(pairs=1,undefined=int(w is None),tie=int(full==0 or w==0),
                raw_reverse=int(raw is not None and raw*full<0),
                reverse=int(w is not None and w*full<0),
                both_gt1=int(w is not None and w*full<0 and min(abs(w),abs(full))>1),
                source_undefined=int(wbox is None),
                persistent=int(wbox is not None and ((s[0]>0 and wbox[1]<0) or (s[1]<0 and wbox[0]>0))),
                narrower=int(t[1]-t[0]<l[1]-l[0]),
                identified=int(t[0]>0 or t[1]<0),ambiguous=int(t[0]<0<t[1]),
                zero_boundary=int(0 in t))


def compute():
    boxes=defaultdict(Counter)
    masked=defaultdict(lambda:defaultdict(Counter))
    for row in csv.DictReader(open('date_counts.csv')):
        boxes[int(row['year'])][tuple(int(row[k]) for k in ('start_min','start_max','end_min','end_max'))]+=int(row['heads'])
    for row in csv.DictReader(open('masked.csv')):
        masked[int(row['year'])][row['schedule']][int(row['first']),int(row['last'])]+=int(row['heads'])
    for row in csv.DictReader(open('selection.csv')):
        assert sum(boxes[int(row['year'])].values())==int(row['retained'])
    annual={y:year_results(boxes[y],masked[y]) for y in YEARS if sum(boxes[y].values())>=50}
    labels='reference raw weighted source_min source_max weighted_min weighted_max tight_min tight_max loose_min loose_max'
    save('annual.csv','year schedule '+labels,((y,k,*arr(vals)) for y,data in annual.items() for k,vals in data.items()))
    pairs=[y for y in annual if y+1 in annual]
    assert len(pairs)>=5
    details=[]
    summary=[]
    primary=Counter()
    for prefix in ('','weekly_'):
        for a,b in product(['early','late'],repeat=2):
            old,new=prefix+a,prefix+b
            counts=Counter()
            for y in pairs:
                vals=changes(annual[y][old],annual[y+1][new])
                f=flags(vals)
                details.append((y,y+1,old,new,*arr(vals),*f.values()))
                counts.update(f)
            if not prefix and old!=new:
                primary.update(counts)
            summary.append((old,new,*(counts[k] for k in f)))
    keys=' '.join(f)
    save('shifts.csv','old_year new_year old new '+labels+' '+keys,details)
    save('summary.csv','old new '+keys,summary)
    print('Primary cross-schedule comparisons')
    for key in f:
        print(key,primary[key])
    print('Predictions 1, 2, 3',*(primary[k]>0 for k in ['reverse','persistent','narrower']))


if __name__=='__main__':
    compute()
