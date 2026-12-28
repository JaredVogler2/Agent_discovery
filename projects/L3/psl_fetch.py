"""Retrieve public annual NOAA PSL OISST files in a separate cache."""
from pathlib import Path
import sys,shutil
from concurrent.futures import ThreadPoolExecutor
from urllib.request import urlopen
from time import sleep

def annual(y):
    return f'https://downloads.psl.noaa.gov/Datasets/noaa.oisst.v2.highres/sst.day.mean.{y}.nc'

def fetch(y):
    p=root/f'{y}.nc'
    if p.exists():return
    temp=p.with_suffix('.partial')
    for attempt in range(3):
        try:
            with urlopen(annual(y),timeout=210) as f, temp.open('wb') as out:
                n=int(f.headers['Content-Length']) if f.headers.get('Content-Length') else None
                shutil.copyfileobj(f,out,1024*1024)
            if n and temp.stat().st_size!=n: raise ValueError('partial response')
            with temp.open('rb') as f: assert f.read(4)==b'\x89HDF'
            temp.replace(p)
            print(y,p.stat().st_size,flush=True)
            return
        except Exception as err:
            print(y,repr(err),flush=True)
            if attempt==2:raise
            sleep(5)

if __name__=='__main__':
    root=Path(sys.argv[1])
    root.mkdir(parents=True,exist_ok=True)
    years=list(map(int,sys.argv[2:])) or list(range(1992,1999))
    with ThreadPoolExecutor(2) as pool:list(pool.map(fetch,years))
