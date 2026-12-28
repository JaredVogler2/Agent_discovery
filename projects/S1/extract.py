"""USDA national Crop Progress text reports to current and next-release margins."""
import csv, hashlib, re, sys, time
from datetime import date, datetime, timedelta
from pathlib import Path
from urllib.request import urlopen

ROOT='https://esmis.nal.usda.gov'
YEARS={'Iowa':range(2018,2022),'Illinois':range(2022,2026)}


def fetch(cache,key,url):
    p=cache/key
    if not p.exists():
        for i in range(4):
            try:
                with urlopen(url,timeout=60) as h:
                    data=h.read()
                assert len(data)>2000
                p.write_bytes(data)
                break
            except Exception:
                if i==3:
                    raise
                time.sleep(2+i)
    return p.read_bytes()


def reports(cache,year,month):
    key=f'{year}-{month:02}'
    raw=fetch(cache,key+'.html',ROOT+'/publication/crop-progress?date='+key)
    for url,release in re.findall(r'href="([^"]+\.txt)"[^>]*><span[^>]*><time datetime="(\d{4}-\d+-\d+)',raw.decode()):
        if release.startswith(key) and url.startswith('/sites/default/release-files/'):
            yield date.fromisoformat(release),ROOT+url


def download(cache,state):
    cache.mkdir(parents=True,exist_ok=True)
    files={}
    for year in YEARS[state]:
        for month in (4,5,6):
            items=dict(reports(cache,year,month))
            assert 3<=len(items)<=6,(year,month,items)
            files.update(items)
    with open(state+'-sources.csv','w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow('release url sha256'.split())
        for release,url in sorted(files.items()):
            raw=fetch(cache,str(release)+'.txt',url)
            writer.writerow([release,url,hashlib.sha256(raw).hexdigest()])
            out.flush()


if __name__=='__main__':
    download(Path(sys.argv[1]),sys.argv[2])
