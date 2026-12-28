"""Retrieve EIA-930 public data with no API key. Write compact study windows."""
import csv
from datetime import datetime, timedelta
import gzip
from hashlib import sha256
import io
from pathlib import Path
import urllib.request

HOME = Path(__file__).resolve().parent
WEEKS = ('02-05','05-06','07-08','08-05','09-02','10-07','11-04','12-02')
BASE = 'https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/'

def retrieve():
    targets = {datetime.fromisoformat('2024-'+w)+timedelta(hours=h):(w,h)
               for w in WEEKS for h in range(-2,170)}
    records, sources = [], []
    for term in ('Jan_Jun','Jul_Dec'):
        url = BASE+'EIA930_INTERCHANGE_2024_'+term+'.csv'
        with urllib.request.urlopen(url, timeout=180) as inp:
            blob = inp.read()
            sources.append((url,inp.headers.get('Last-Modified'),len(blob),sha256(blob).hexdigest()))
        rows = csv.reader(io.TextIOWrapper(io.BytesIO(blob), encoding='utf-8-sig', newline=''))
        header = next(rows)
        assert header[6]=='UTC Time at End of Hour' and header[4]=='Interchange (MW)'
        seen = {}
        for row in rows:
            if not row:
                continue
            a,_,_,b,value,_,stamp,_,_ = row
            if stamp not in seen:
                seen[stamp] = targets.get(datetime.strptime(stamp,'%m/%d/%Y %I:%M:%S %p'))
            if seen[stamp]:
                records.append((*seen[stamp],a,b,value))
        print(sources[-1],len(seen),len(records),flush=True)
    out = io.StringIO()
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow(('week','hour','reporter','neighbor','MW'))
    writer.writerows(sorted(records))
    (HOME/'raw.csv.gz').write_bytes(gzip.compress(out.getvalue().encode(),mtime=0))
    with (HOME/'sources.csv').open('w') as fp:
        writer = csv.writer(fp,lineterminator='\n')
        writer.writerow(('URL','last_modified','bytes','sha256'))
        writer.writerows(sources)

if __name__ == '__main__':
    retrieve()
