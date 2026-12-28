"""Supplement NOAA template citations using the linked study metadata."""
from concurrent.futures import ThreadPoolExecutor
import csv
import json
from pathlib import Path
import sys
import time
from urllib.request import urlopen


def study(row):
    sid = row['NOAA_Landing_Page'].rstrip('/').split('/')[-1]
    url = f'https://www.ncei.noaa.gov/pub/data/metadata/published/paleo/json/noaa-tree-{sid}.json'
    p = root/(sid+'.json')
    for k in range(3):
        if p.exists():
            break
        try:
            p.write_bytes(urlopen(url, timeout=25).read())
        except OSError:
            time.sleep(1+k)
    if not p.exists():
        return [row['code'], url, 'unavailable', '', '', '']
    try:
        d = json.loads(p.read_bytes(), strict=False)
    except UnicodeDecodeError:
        d = json.loads(p.read_bytes().decode("latin-1"), strict=False)
    return [row['code'], url, d['doi'], d['dataLicenseDescription'], d['dataLicenseUrl'],
            json.dumps([{k:v for k,v in item.items() if k != 'abstract'}
                        for item in d['publication']], ensure_ascii=False)]


if __name__ == '__main__':
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=True)
    for state in sys.argv[2:]:
        with open(state+'-metadata.csv') as f, open(state+'-sources.csv', 'w') as out:
            writer = csv.writer(out)
            writer.writerow(['code','metadata','doi','license','license_url','publications'])
            with ThreadPoolExecutor(3) as pool:
                writer.writerows(pool.map(study, csv.DictReader(f)))
