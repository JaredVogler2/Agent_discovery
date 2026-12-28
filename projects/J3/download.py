"""Download monthly reporting archives to an external cache. Preserve their hashes."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import time,sys,zipfile,shutil,urllib.request
import hashlib,csv

def fetch(m):
    url=f'https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_2024_{m}.zip'
    p=Path(sys.argv[1])/f'{m}.zip'
    p.parent.mkdir(exist_ok=True,parents=True)
    if not p.exists():
        for attempt in range(4):
            try:
                tmp=p.with_suffix('.part')
                with urllib.request.urlopen(url,timeout=120) as resp, tmp.open('wb') as out:
                    shutil.copyfileobj(resp,out)
                assert zipfile.is_zipfile(tmp)
                tmp.replace(p)
                break
            except Exception as ex:
                print(m,ex,flush=True)
                if attempt==3:raise
                time.sleep(2**attempt)
    with p.open('rb') as f:
        digest=hashlib.file_digest(f,'sha256').hexdigest()
    print(m,p.stat().st_size,flush=True)
    return m,url,p.stat().st_size,digest

if __name__=='__main__':
    with ThreadPoolExecutor(3) as pool:
        table=list(pool.map(fetch,range(1,13)))
    with open('manifest.csv','w') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['month','url','bytes','sha256'])
        out.writerows(table)
