"""Download NOAA USCRN annual files and write the exact subset used by K1."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timedelta
import gzip,hashlib,io,csv,sys,time
from pathlib import Path
from urllib.request import urlopen

sites={'TX_Muleshoe_19_S':'03054','OK_Stillwater_2_W':'53926','KS_Manhattan_6_SSW':'53974',
       'NE_Lincoln_11_SW':'94996','IA_Des_Moines_17_E':'54902','MO_Chillicothe_22_ENE':'13301',
       'IL_Champaign_9_SW':'54808','AR_Batesville_8_WNW':'23904'}
base='https://www.ncei.noaa.gov/pub/data/uscrn/products/hourly02/'

def subset(args):
    site,y,cache=args
    name=f'CRNH0203-{y}-{site}.txt'
    url=base+str(y)+'/'+name
    path=cache/name
    if not path.exists():
        for attempt in range(4):
            try:
                raw=urlopen(url,timeout=70).read()
                if len(raw)<1_000_000 or b'<html' in raw[:400]:
                    raise ValueError('incomplete station file '+name)
                path.write_bytes(raw)
                break
            except Exception:
                if attempt==3:raise
                time.sleep(2**attempt)
    data=path.read_bytes()
    rows=[]
    start=datetime(y,5,1)
    for line in data.decode('ascii').splitlines():
        parts=line.split()
        assert len(parts)==38 and int(parts[0])==int(sites[site]),(name,len(parts))
        t=datetime.strptime(parts[3]+parts[4].zfill(4),'%Y%m%d%H%M')-timedelta(hours=1)
        if start-timedelta(days=1)<=t<=start+timedelta(weeks=21):
            assert t.minute==0
            rows.append([site,sites[site],parts[1],parts[2],parts[3],parts[4],
                         t.strftime('%Y-%m-%dT%H'),parts[12],parts[28],*parts[33:36]])
    print(site,y,len(rows),flush=True)
    return [site,y,url,hashlib.sha256(data).hexdigest(),len(data),len(rows)],rows

def main(cache, years=range(2021,2025)):
    cache.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        out=list(pool.map(subset,[(s,y,cache) for s in sites for y in years]))
    with open('manifest.csv','w',newline='') as f,gzip.GzipFile('inputs.csv.gz','wb',mtime=0) as z,io.TextIOWrapper(z) as g:
        meta=csv.writer(f,lineterminator='\n')
        records=csv.writer(g,lineterminator='\n')
        meta.writerow('site year url sha256 bytes selected'.split())
        records.writerow('site WBAN UTC_DATE UTC_TIME LST_DATE LST_TIME local_hour_start P_CALC SOIL_MOISTURE_5 SOIL_TEMP_5 SOIL_TEMP_10 SOIL_TEMP_20'.split())
        for m,r in out:
            meta.writerow(m)
            records.writerows(r)

if __name__=='__main__':
    main(Path(sys.argv[1]))
