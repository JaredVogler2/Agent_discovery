"""Audit valid paired date fields against expenditure-file coverage."""
from collections import Counter, defaultdict
from datetime import date
from extract import ERAS, emit

def audit(era,ledger,scores):
    cells=defaultdict(Counter)
    for stem,r in ledger.items():
        p=dict(r)
        if len(r)!=2 or set(p)!={1,2} or not all(p.values()):
            continue
        y=date.fromordinal(p[1]).year
        if y not in ERAS[era]:
            continue
        label=('2001-03' if y<=2003 else '2004-05') if era=='dev' else {'hold':'2006-11','early':'1998-00'}[era]
        k=p[2]-p[1]
        status=sum(scores.get(10*stem+i,[0])[0]>0 for i in (1,2))
        cells[label,'seven' if k==7 else 'other'][status]+=1
        if k!=7:
            cells[label,{0:'zero',8:'eight'}.get(k,'remainder')][status]+=1
    rows=[]
    for label in sorted({y for y,_ in cells}):
        parts=['zero','eight','remainder']
        split=all(min(cells[label,t][i] for t in parts)>=50 for i in [0,1,2])
        for tag in ['seven','other']+(parts if split else []):
            a=cells[label,tag]
            n=a.total()
            if n<50:
                continue
            full=all(v>=50 for v in a.values()) and not (label>="2004" and tag=="seven")  # protect differencing against published week margins
            frac=a[2]/n
            verdict='pass' if (frac<.1 if label>='2004' and tag=='seven' else frac>=.8) else 'fail'
            if tag in parts:
                verdict='descriptive'
            rows.append([label,tag,n,*([a[2],a[1],a[0],frac] if full else ['suppressed']*4),verdict])
    emit(era+'-spacing','period gap n both one neither fraction_both test'.split(),rows)
