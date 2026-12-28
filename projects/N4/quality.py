"""Post-selection check of event treatment and companion hourly summaries."""
import csv
import datetime
import io
from pathlib import Path
import sys
import zipfile
from analyze import panels, U


def audit(cache):
    selected = {}
    for (year, site, poc), x in panels('holdout').items():
        if site.startswith('56-033-'):
            for j, ys in x.items():
                for i, y in enumerate(ys):
                    day = datetime.date(year, 1, 1)+datetime.timedelta(days=42*j+i)
                    selected[site, poc, day.isoformat()] = y/U
    with zipfile.ZipFile(cache/'daily_88101_2024.zip') as archive, archive.open('daily_88101_2024.csv') as f:
        out = csv.writer(sys.stdout)
        out.writerow('site poc date mean county duration standard event count percent reported method instrument'.split())
        for r in csv.DictReader(io.TextIOWrapper(f, encoding='utf-8-sig')):
            site = '-'.join(r[k] for k in ('State Code', 'County Code', 'Site Num'))
            key = site, int(r['POC']), r['Date Local']
            if key in selected:
                fields = ['County Name','Sample Duration','Pollutant Standard','Event Type',
                          'Observation Count','Observation Percent','Arithmetic Mean','Method Code','Method Name']
                out.writerow([*key, selected[key], *(r[k] for k in fields)])


def summarize():
    with open('county.csv') as f:
        d = list(csv.DictReader(f))
    from collections import Counter
    for label in ('all', 'over35'):
        x = [r for r in d if label == 'all' or float(r['mean']) > 35]
        print(label, Counter((r['duration'], r['event'], r['method']) for r in x))
        hrs = [r for r in x if r['duration'] == '1 HOUR' and r['event'] != 'Excluded']
        print('unique matched days', len({(r['site'], r['date']) for r in hrs}))
        print('hours', Counter(r['count'] for r in hrs))
        print('largest absolute difference', max(abs(float(r['reported'])-float(r['mean'])) for r in hrs))


if __name__ == '__main__':
    if len(sys.argv) > 1:
        audit(Path(sys.argv[1]))
    else:
        summarize()
