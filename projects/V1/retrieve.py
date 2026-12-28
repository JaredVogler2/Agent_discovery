"""NOAA tree series. Select only the requested frames before decoding widths."""
import csv,hashlib,json,re,subprocess,sys
from collections import Counter
from decimal import Decimal,InvalidOperation
from pathlib import Path

BASE='https://www.ncei.noaa.gov/pub/data/paleo/treering/measurements/northamerica/usa/'
CACHE=Path('scratch')
CACHE.mkdir(exist_ok=True)
def fetch(url):
    p=CACHE/Path(url).name
    if not p.exists():p.write_bytes(subprocess.check_output(['curl','-fsSL','--retry','3','--max-time','60',url]))
    return p.read_bytes()

def save(name,head,rows):
    with open(name+'.csv','w') as f:csv.writer(f,lineterminator='\n').writerows([head]+rows)

def panel(part):
    years=range(1760+120*part,1880+120*part)
    log=[]
    series=[]
    for i in range(618,624):
        site=f'az{i}'
        url=BASE+site+'-rwl-noaa.txt'
        raw=fetch(url)
        text=raw.decode('utf-8-sig')
        def field(k):return re.search(r'^# *'+k+r':(.*)$',text,re.M)[1].strip()
        meta=field('Study_Level_JSON_Metadata')
        try:d=json.loads(fetch(meta),strict=False)
        except UnicodeDecodeError:d=json.loads(fetch(meta).decode('latin-1'),strict=False)
        log.append([site,url,hashlib.sha256(raw).hexdigest(),field('Study_Name'),field('Investigators'),
                    field('NOAA_Landing_Page'),meta,d['doi'],field('Published_Title'),field('DOI'),
                    d.get('dataLicenseDescription',''),d.get('dataLicenseUrl','')])
        names=re.search('^age_CE\t(.*)$',text,re.M)[1].strip().split('\t')
        assert len(names)==len(set(names))
        records={}
        for line in text.splitlines():
            if line.startswith('#') or not line or line.startswith('age_CE'):continue
            key,rest=line.split('\t',1)
            if int(key) in years:
                assert int(key) not in records
                records[int(key)]=rest.split('\t')
        for col,name in enumerate(names):
            assert name.endswith('_raw') and '## '+name+'\ttotal ring width,' in text
            for y0 in [years.start,years.start+60]:
                try:
                    z=[Decimal(records[t][col])*1000 for t in range(y0,y0+60)]
                    if any(not a.is_finite() or a<0 for a in z):raise InvalidOperation
                    v=tuple(map(int,z))
                    assert list(v)==z
                except (InvalidOperation,IndexError,KeyError):v=None
                series.append((y0,site,name[:-4],v))
    counts=Counter((t,v) for t,s,k,v in series if v is not None)
    out=[]
    audit=[]
    for t,s,k,v in sorted(series):
        issue='missing' if not v else 'duplicate' if counts[t,v]>1 else 'kept'
        audit.append([t,s,k,issue])
        if issue=='kept':out.append([t,s,k,*v])
    if part==0:
        save('metadata','site url sha256 study investigators landing metadata doi paper paper_doi license license_url'.split(),log)
    else:
        with open('metadata.csv') as f:assert [r[2] for r in list(csv.reader(f))[1:]]==[r[2] for r in log]
    save(f'audit{part}',['frame','site','tree','status'],audit)
    save(f'widths{part}',['frame','site','tree']+list(range(60)),out)
    sizes=Counter((r[0],r[1]) for r in out)
    print(sizes)
    if len(sizes)!=12 or min(sizes.values())<6:print('INCOMPLETE PANEL')
if __name__=='__main__':panel(int(sys.argv[1]))
