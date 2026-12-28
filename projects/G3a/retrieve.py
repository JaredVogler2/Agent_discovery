"""Rebuild station-year dry/wet input from NOAA in a user-supplied new directory."""
import calendar
import csv
import hashlib
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.request import urlopen

STATIONS = ['USW00012839', 'USW00013960', 'USW00014922',
            'USW00023183', 'USW00024233', 'USW00094789']
BASE = 'https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/'


def parse(text, station):
    days = defaultdict(list)
    for line in text.splitlines():
        if line[17:21] != 'PRCP' or not 1991 <= int(line[11:15]) <= 2020:
            continue
        assert line[:11] == station and len(line) >= 269
        y, m = int(line[11:15]), int(line[15:17])
        for d in range(calendar.monthrange(y,m)[1]):
            offset = 21 + 8*d
            days[y,m,d].append(line[offset:offset+8])
    flags = Counter()
    for y in range(1991, 2021):
        series = []
        rejected = Counter()
        for m in range(1, 13):
            for d in range(calendar.monthrange(y,m)[1]):
                values = days[y,m,d]
                if len(values) != 1:
                    rejected['absent' if not values else 'duplicate'] += 1
                    continue
                token = values[0]
                amount = int(token[:5])
                measurement, quality, source = token[5:]
                flags[token[5:].replace(' ', '_')] += 1
                if amount < 0:
                    rejected['negative_or_missing'] += 1
                elif quality != ' ':
                    rejected['quality'] += 1
                elif source == ' ':
                    rejected['source'] += 1
                elif measurement not in ' ABCDEFGT':
                    rejected['measurement'] += 1
                else:
                    series.append('0' if measurement == 'T' or amount == 0 else
                                  '1' if amount < 10 else '2')
        yield y, rejected, ''.join(series) if not rejected else '', flags


def rebuild(directory):
    directory.mkdir(exist_ok=False, parents=True)
    tables = {
        'years': [['station','year','excluded_days','reasons','categories']],
        'sources': [['station','url','sha256','last_modified']],
        'flags': [['station','measurement_quality_source','count']]
    }
    for station in STATIONS:
        url = BASE + station + '.dly'
        with urlopen(url, timeout=60) as res:
            raw = res.read()
            tables['sources'].append([station,url,hashlib.sha256(raw).hexdigest(),
                                      res.headers.get('Last-Modified','')])
        for year, rejected, series, flags in parse(raw.decode('ascii'), station):
            reason = ' '.join(f'{k}={v}' for k,v in sorted(rejected.items()))
            tables['years'].append([station, year, sum(rejected.values()), reason, series])
        tables['flags'].extend([station,k,v] for k,v in sorted(flags.items()))
        print(station, sum(flags.values()), flush=True)
    for name, rows in tables.items():
        with (directory/(name+'.csv')).open('w', newline='') as f:
            csv.writer(f, lineterminator='\n').writerows(rows)


if __name__ == '__main__':
    rebuild(Path(sys.argv[1]))
