"""Cache the catalogs once. Keep the source EFN extract outside the repository."""
import csv,hashlib,json,sys,io
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode

JPL='https://ssd-api.jpl.nasa.gov/fireball.api?vel-comp=true'
EFN='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urlencode({'-source':'J/A+A/667/A157/catalog',
        '-out':'Code,Obs.date,Phi-beg,H-beg,Phi-max,H-max,Vinf,e_Vinf,Vmax','-out.max':'unlimited'})

END='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urlencode({'-source':'J/A+A/667/A157/catalog',
        '-out':'Code,H-end,Hvter,Vter,ZenDis','-out.max':'unlimited'})

def fetch(url,target):
    if not target.exists():
        raw=urlopen(url,timeout=90).read()
        target.write_bytes(raw)
    return target.read_bytes()

def jpl(root):
    raw=fetch(JPL,root/'fireball.json')
    data=json.loads(raw)
    assert data['signature']['version']=='1.2',data['signature']
    assert int(data['count'])==len(data['data'])
    rows=[dict(zip(data['fields'],line,strict=True)) for line in data['data']]
    return [r for r in rows if r['date']<'2026-01-01']

def efn(root,url=EFN,name='efn.tsv'):
    raw=fetch(url,root/name)
    source=[line for line in raw.decode('utf-8-sig').splitlines() if line.strip() and not line.startswith('#')]
    reader=csv.reader(source,delimiter='\t')
    fields=[k.strip() for k in next(reader)]
    next(reader)
    next(reader)
    rows=[dict(zip(fields,(v.strip() for v in line),strict=True)) for line in reader]
    assert len(rows)==824,len(rows)
    return rows

def write(path,rows):
    text=io.StringIO()
    w=csv.DictWriter(text,list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    raw=text.getvalue().encode()
    path.write_bytes(raw)
    print(path.name,len(rows),hashlib.sha256(raw).hexdigest())

if __name__=='__main__':
    root=Path(sys.argv[1])
    root.mkdir(exist_ok=True)
    for name in sys.argv[2:] or ['jpl','efn','terminal']:
        write(root/(name+'.csv'),{'jpl':jpl,'efn':efn,'terminal':lambda folder:efn(folder,END,'terminal.tsv')}[name](root))
