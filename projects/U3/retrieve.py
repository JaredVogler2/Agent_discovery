"""Archive a joined BLS panel. Online only, write into a fresh directory."""
import csv, hashlib, io, sys
from datetime import date
from decimal import Decimal
from pathlib import Path
from urllib.request import urlopen

dest = Path(sys.argv[1])
dest.mkdir(exist_ok=False)
codes = "000000 110099 230000 320000 340000 420000 440000 480099 510000 520000 530000 540099 610000 620000 710000 720000 810000 910000 923000 929000".split()
months = ["2015-12"] + [f"{y}-{m:02}" for y in range(2016, 2026) for m in range(1, 13)]
def rows(name):
    url = 'https://download.bls.gov/pub/time.series/jt/jt.' + name
    with urlopen(url, timeout=120) as response:
        data = response.read()
        modified = response.headers.get('Last-Modified')
    info = [url, date.today().isoformat(), modified, len(data), hashlib.sha256(data).hexdigest()]
    with (dest/'manifest.csv').open('a') as f:
        csv.writer(f).writerow(info)
    return csv.DictReader(io.StringIO(data.decode('utf-8-sig')), delimiter='\t')

names = {row['industry_code']:row['industry_text'].strip() for row in rows('industry')}
panel = {}
for name, suffix in [('data.2.JobOpenings','JOL'),('data.3.Hires','HIL')]:
    ids = {'JTU'+c+'000000000'+suffix:c for c in codes}
    for line in rows(name):
        r = {k.strip():v.strip() for k,v in line.items() if k}
        key = r['series_id']
        month = r['year']+'-'+r['period'][1:]
        if key in ids and month in months:
            idx = (ids[key], month, suffix)
            n = Decimal(r['value'])*1000
            assert n == int(n) and n >= 0 and idx not in panel, idx
            panel[idx] = (int(n), r.get('footnote_codes',''))
with (dest/'panel.csv').open('w') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['code','industry','month','stock','hires','stock_flag','hires_flag'])
    for c in codes:
        for m in months:
            v,fv = panel[c,m,'JOL']
            h,fh = panel[c,m,'HIL']
            w.writerow([c,names[c],m,v,h,fv,fh])
