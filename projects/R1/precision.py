"""Pre-specified diagnostic controls motivated by initial outcomes."""
from collections import Counter
from fractions import Fraction as F
from screen import groups, inspect, screen, interval
from analyze import solve


def bounds(r):
    t,y=r['months'],r['ratings']
    for i,s in enumerate(y):
        if s<=4:
            return t[i-1],t[i]
    return t[-1],float('inf')


def phase(panel,base,follow):
    d=Counter()
    for rec in panel:
        l,u=bounds(rec)
        # Lower end open, except when represented by first allowed hundredth.
        a=max(1,100*l-base-follow+1)
        b=100*u+base+follow
        d[min(a,6001),min(b,6001)]+=F(1,len(panel))
    return d


def compressed(dists):
    # Endpoint atoms preserve every possible overlap.
    ticks=sorted(set(t for d in dists for pair in d for t in pair))
    label={t:i+1 for i,t in enumerate(ticks)}
    dd=[{(label[l],label[h]):w for (l,h),w in d.items()} for d in dists]
    val,prefix,runs=solve(dd,len(ticks))
    witness=[(ticks[i-1],ticks[j-1]) for i,j,c in runs if c==0]
    return val,prefix,witness


def ohio(rows,mode):
    rec=inspect(rows,'loose')
    if not isinstance(rec,dict) or rec['ratings']!=sorted(rec['ratings'],reverse=True):
        return None
    if len({(r['type'],r['surface'][0]) for r in rows})!=1:
        return None
    if mode=='exception' and any(r['surface']!=rows[0]['surface'] and
         not (i==6 and r['era']=='2012' and r['surface'][1:]=='NN')
         for i,r in enumerate(rows)):
        return None
    return interval(rec)


def main():
    panels=dict(groups())
    loose=[rows for rows in panels['OH',2012] if isinstance(inspect(rows,'loose'),dict)]
    pairs=Counter((a['surface'][1:]!=b['surface'][1:] and b['surface'][1:]=='NN',
                   a['deck']!=b['deck']) for rows in loose for a,b in [rows[-2:]]
                  if a['surface']!=b['surface'])
    print('OH 2017–18 changed 108, suffix changed to NN / deck change',pairs)
    for mode in ('exception','symmetric'):
        counts=[Counter(filter(None,(ohio(r,mode) for r in panels['OH',y]))) for y in (2012,2019)]
        dists=[{k:F(w,c.total()) for k,w in c.items()} for c in counts]
        val=solve(dists)[0]
        print('OH',mode,*[c.total() for c in counts],val,float(val))
    pa=[screen(panels['PA',year])[0] for year in (2012,2019)]
    for records in pa:
        intervals=list(map(bounds,records))
        print('PA n, U<=48, L<48, U=48, L=48',len(records),
              sum(u<=48 for l,u in intervals),sum(l<48 for l,u in intervals),
              sum(u==48 for l,u in intervals),sum(l==48 for l,u in intervals))
    for base,follow in [(0,0),(1,0),(0,1),(49,49),(25,25),(25,26)]:
        val,prefix,witness=compressed([phase(recs,base,follow) for recs in pa])
        print('PA',base,follow,val,float(val),prefix,witness)


if __name__=='__main__':
    main()
