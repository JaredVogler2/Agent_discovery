"""Download NOAA template files named in the frozen directory sample."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from time import sleep
from urllib.request import urlopen
import sys

BASE = 'https://www.ncei.noaa.gov/pub/data/paleo/treering/measurements/northamerica/usa/'


def source(code):
    return BASE + code + '-rwl-noaa.txt'


def codes(state):
    return [c for c in Path('transfer-codes.txt' if state in ('co', 'ut') else 'collections.txt').read_text().splitlines() if c.startswith(state)]


def fetch(cache, code):
    path = cache/(code+'.txt')
    if path.exists():
        return
    for attempt in range(3):
        try:
            data = urlopen(source(code), timeout=45).read()
            assert b'Data:' in data and b'NOAA_Landing_Page' in data
            path.write_bytes(data)
            return
        except Exception as err:
            print(code, attempt, err, flush=True)
            sleep(2**attempt)
    raise IOError(code)


if __name__ == '__main__':
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda c: fetch(root, c), codes(sys.argv[2])))
