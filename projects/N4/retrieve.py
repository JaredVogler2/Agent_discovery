"""Build compact complete-block records from EPA daily summaries."""
from collections import Counter, defaultdict
import csv
import datetime as dt
import gzip
from hashlib import sha256
import io
from pathlib import Path
import sys
from urllib.request import urlretrieve
import zipfile

STATES = set(range(1, 57)) - {2, 3, 7, 14, 15, 43, 52}


def extract(cache, year, out, audit):
    name = f'daily_88101_{year}.zip'
    path = cache / name
    url = 'https://aqs.epa.gov/aqsweb/airdata/' + name
    if not path.exists():
        urlretrieve(url, path)
    print(year, url, sha256(path.read_bytes()).hexdigest(), file=audit)
    counts = Counter()
    formats = Counter()
    days = defaultdict(dict)
    origin = dt.date(year, 1, 1)
    with zipfile.ZipFile(path) as z, z.open(name.replace('.zip', '.csv')) as f:
        for r in csv.DictReader(io.TextIOWrapper(f, encoding='utf-8-sig')):
            counts['records'] += 1
            if int(r['State Code']) not in STATES:
                continue
            formats[r['Sample Duration'], r['Pollutant Standard'],
                    r['Event Type'], r['Units of Measure']] += 1
            if not (r['Pollutant Standard'] == 'PM25 24-hour 2012'
                    and r['Sample Duration'] in ('24-HR BLK AVG', '1 HOUR')
                    and r['Event Type'] in ('None', 'Included', 'No Events', 'Events Included')
                    and r['Units of Measure'] == 'Micrograms/cubic meter (LC)'):
                continue
            counts['continuous'] += 1
            if float(r['Observation Percent'] or '0') < 75:
                continue
            i = (dt.date.fromisoformat(r['Date Local']) - origin).days
            if not 0 <= i < 336:
                continue
            counts['accepted_rows'] += 1
            site = '-'.join(r[k] for k in ('State Code', 'County Code', 'Site Num'))
            stream = days[site, int(r['POC'])]
            y = float(r['Arithmetic Mean'])
            if i in stream and stream[i] != y:
                if stream[i] is not None:
                    counts['conflicts'] += 1
                stream[i] = None
            else:
                stream[i] = y
    chosen = {}
    counts['POCs'] = len(days)
    for (site, poc), stream in sorted(days.items()):
        blocks = {}
        for j in range(8):
            ys = [stream.get(i) for i in range(42*j, 42*j+42)]
            if None not in ys:
                blocks[j] = ys
        counts[f'POCs_{len(blocks)}'] += 1
        if len(blocks) >= 4 and (site not in chosen or len(chosen[site][1]) < len(blocks)):
            chosen[site] = poc, blocks
    for site, (poc, blocks) in chosen.items():
        for j, ys in blocks.items():
            out.writerow([year, site, poc, j, *ys])
            counts['blocks'] += 1
    print('sites', len(chosen), dict(sorted(counts.items())), file=audit)
    for keys, count in sorted(formats.items()):
        print(*keys, count, sep=' | ', file=audit)
    audit.flush()


if __name__ == '__main__':
    cache = Path(sys.argv[1])
    cache.mkdir(parents=True, exist_ok=True)
    split = sys.argv[2]
    years = {'development': (2021, 2022, 2023), 'holdout': (2024,)}[split]
    with open(split+'-audit.txt', 'w') as audit, gzip.GzipFile(split+'.csv.gz', 'wb', mtime=0) as f, io.TextIOWrapper(f) as txt:
        out = csv.writer(txt)
        out.writerow(['year', 'site', 'poc', 'block', *range(42)])
        for year in years:
            extract(cache, year, out, audit)
