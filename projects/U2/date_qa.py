"""Development-only quality check of released week-start spacing. No EXPD records."""
from extract import ERAS,ROOT,fetch,rows,zipfile,io,PurePosixPath,defaultdict,datetime,Counter,csv,hashlib


def dates():
    table=defaultdict(dict)
    with open('dev-manifest.csv') as f:
        files=list(csv.DictReader(f))
    for item in files:
        raw=fetch(item['url'])
        assert hashlib.sha256(raw).hexdigest()==item['sha256']
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            for path in z.namelist():
                n=PurePosixPath(path).name.lower()
                if not n.startswith('fmld') or not n.endswith('.csv'):
                    continue
                for key,w,yy,mm,dd in rows(z,path,'NEWID WEEKI STRTYEAR STRTMNTH STRTDAY'):
                    try:
                        d=datetime.date(yy,mm,dd)
                    except (TypeError,ValueError):
                        continue
                    assert w not in table[key//10]
                    table[key//10][w]=d
    return table


def main():
    gaps=Counter()
    years=Counter()
    for p in dates().values():
        if len(p)==2 and p[1].year in ERAS['dev']:
            diff=(p[2]-p[1]).days
            gaps[diff]+=1
            years[p[1].year,diff==7]+=1
    print('year,seven,other')
    for y in ERAS['dev']:
        print(y,years[y,True],years[y,False])
    print('difference histogram with at least 50 matches',sorted((k,v) for k,v in gaps.items() if v>=50))
    print('other combined',sum(v for v in gaps.values() if v<50))


if __name__=='__main__':
    main()
