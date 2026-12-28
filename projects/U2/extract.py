"""Download public BLS ZIPs in memory. Emit only aggregate summaries."""
import csv,sys,hashlib,time,io,zipfile,datetime
from pathlib import PurePosixPath
from urllib.request import urlopen
from collections import defaultdict,Counter
from decimal import Decimal
from math import fsum

ERAS={'dev':range(2001,2006),'hold':range(2006,2012),'early':range(1998,2001)}
COLUMNS='cap30 cap10 cap60 all30 distinct30 utility'.split()
ROOT='https://www.bls.gov/cex/pumd/data/comma/'


def parse(x):
    x=x.strip()
    if not x or x in ('.','NA'):
        return None
    v=Decimal(x)
    assert v==int(v)
    return int(v)


def rows(z,path,names):
    with io.TextIOWrapper(z.open(path),encoding='latin1',newline='') as f:
        rdr=csv.reader(f)
        hdr=[v.strip().upper() for v in next(rdr)]
        indices=[hdr.index(n) for n in names.split()]
        for row in rdr:
            if row:
                yield tuple(parse(row[i]) for i in indices)


def fetch(url):
    for trial in range(3):
        try:
            with urlopen(url,timeout=90) as src:
                raw=src.read()
            assert zipfile.is_zipfile(io.BytesIO(raw))
            return raw
        except Exception:
            if trial==2: raise
            time.sleep(3)


def read(era):
    ledger=defaultdict(list)
    manifest=[]
    scores=defaultdict(lambda:[0,0,set(),0])
    for y in ERAS[era]:
        url=ROOT+f'diary{y%100:02}.zip'
        raw=fetch(url)
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            seen=Counter()
            for path in z.namelist():
                name=PurePosixPath(path).name.lower()
                if name.startswith(('fmld','expd')) and name.endswith('.csv'):
                    print(y,name,flush=True)
                    seen[name[:4]]+=1
                    if name.startswith('fmld'):
                        for key,w,yy,mm,dd in rows(z,path,'NEWID WEEKI STRTYEAR STRTMNTH STRTDAY'):
                            assert key%10==w and w in [1,2]
                            try:
                                day=datetime.date(yy,mm,dd).toordinal()
                            except (TypeError,ValueError):
                                day=None
                            ledger[key//10].append((w,day))
            assert seen=={'fmld':4,'expd':4}
            for path in z.namelist():
                name=PurePosixPath(path).name.lower()
                if name.startswith('expd') and name.endswith('.csv'):
                    for key,alloc,ucc in rows(z,path,'NEWID ALLOC UCC'):
                        v=scores[key]
                        v[0]+=1
                        if alloc==0:
                            v[1]+=1
                            if ucc is not None:
                                v[2].add(ucc)
                            if ucc in [260110,260210]:
                                v[3]=1
        manifest.append((y,url,hashlib.sha256(raw).hexdigest()))
    return ledger,scores,manifest


def score(v):
    total,n,codes,utility=v
    return (min(n,30)/30,min(n,10)/10,min(n,60)/60,min(total,30)/30,min(len(codes),30)/30,utility)


def group(era,ledger,scores):
    cells=defaultdict(list)
    counts=Counter()
    for stem,r in ledger.items():
        if len(r)<2:
            counts['unmatched']+=1
            continue
        if len(r)!=2 or {w for w,_ in r}!={1,2}:
            counts['duplicate']+=1
            continue
        a,b=dict(r)[1],dict(r)[2]
        if not a or not b or datetime.date.fromordinal(a).year not in ERAS[era]:
            counts['missing_invalid_outside']+=1
            continue
        if b-a!=7:
            counts['not_seven']+=1
            continue
        for w in (1,2):
            if 10*stem+w not in scores:
                counts['no_exp_week'+str(w)]+=1
        x,y=[score(scores[10*stem+w]) for w in (1,2)]
        cells[a].append(tuple(i-j for i,j in zip(x,y)))
    return cells,counts


def emit(name,fields,rows):
    with open(name+'.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(fields)
        out.writerows(rows)


def mean(records):
    return [fsum(x)/len(records) for x in zip(*records)]


def baseline(cells,tag):
    n=sum(map(len,cells.values()))
    tv=sum(max(len(v)-len(cells.get(t-7,[])),0) for t,v in cells.items())/n
    return [tag,n,tv,*mean([r for v in cells.values() for r in v])]


def main(era):
    ledger,scores,manifest=read(era)
    from spacing import audit
    audit(era,ledger,scores)
    if era!='dev':
        counts=Counter()
        for r in ledger.values():
            p=dict(r)
            if len(r)==2 and set(p)=={1,2} and all(p.values()):
                y=datetime.date.fromordinal(p[1]).year
                if y in ERAS[era]:
                    counts[y,p[2]-p[1]]+=1
        show=lambda n:n if n>=50 or n==0 else '<50'
        for y in ERAS[era]:
            print(y,'seven',show(counts[y,7]),'other',show(sum(n for (yr,k),n in counts.items() if yr==y and k!=7)))
    cells,counts=group(era,ledger,scores)
    chains=[]
    keep={}
    for a in sorted(cells):
        if a-7 in cells:
            continue
        starts=[]
        while a in cells:
            starts.append(a)
            a+=7
        nums=[len(cells[t]) for t in starts]
        if sum(nums)<50:
            continue
        keep.update({t:cells[t] for t in starts})
        L=len(nums)
        b=fsum(1/n for n in nums)/L**2
        chains.append([L,sum(nums),b,*mean([mean(cells[t]) for t in starts])])
    chains.sort(key=lambda z:(-z[0],z[2]))  # stable order for exact ties
    retained=sum(map(len,keep.values()))
    base=[baseline(keep,'retained')] if retained else []
    size=sum(map(len,cells.values()))
    skipped=size-retained
    if size>=50 and (skipped==0 or skipped>=50):
        base.append(baseline(cells,'all'))
    print('unit exclusions and missing-week flags',sorted((k,v if v>=50 else '<50') for k,v in counts.items()))
    print('paired',size if size>=50 else '<50','chains',len(chains),'retained',retained)
    emit(era+'-manifest',['year','url','sha256'],manifest)
    emit(era+'-chains',['weeks','pairs','b',*COLUMNS],chains)
    emit(era+'-units',['scope','pairs','bias',*COLUMNS],base)


if __name__=='__main__':
    main(sys.argv[1])
