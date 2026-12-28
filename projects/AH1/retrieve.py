"""Retrieve frozen IGRA 00 UTC subset, including raw records, without scoring."""
import csv,datetime as dt,gzip,hashlib,io,zipfile,time
from urllib.request import urlopen

stations=['USM00072357','USM00072451']
dates=[dt.date(2026,1,1)+dt.timedelta(days=i) for i in range(90)]
days={d.strftime('%Y %m %d') for d in dates}
base='https://www.ncei.noaa.gov/pub/data/igra/data/'

def fetch(station):
    for url in [base+'data-y2d/'+station+'-data-beg2026.txt.zip',
                base+'data-por/'+station+'-data.txt.zip']:
        for delay in [0,3]:
            try:
                time.sleep(delay)
                with urlopen(url,timeout=90) as f:
                    data=f.read()
                with zipfile.ZipFile(io.BytesIO(data)) as arc:
                    name,=arc.namelist()
                    with arc.open(name) as file:
                        got=set()
                        subset=[]
                        for h in file:
                            assert h[0:1]==b'#' and h[1:12].decode()==station
                            day=h[13:23].decode()
                            records=[next(file) for i in range(int(h[32:36]))]
                            if day in days and h[24:26]==b'00' and day not in got:
                                got.add(day)
                                subset.extend([h,*records])
                if not got:
                    raise ValueError('no selected dates')
                raw=b''.join(subset)
                return raw,[station,url,hashlib.sha256(data).hexdigest(),hashlib.sha256(raw).hexdigest(),len(got)]
            except Exception as error:
                print(url,error,flush=True)
    raise RuntimeError(station)

if __name__=='__main__':
    found=[fetch(station) for station in stations]
    with open('raw.txt.gz','wb') as f:
        f.write(gzip.compress(b''.join(v[0] for v in found),mtime=0))
    with open('manifest.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['station','url','archive_sha256','selected_sha256','profiles'])
        w.writerows(v[1] for v in found)
