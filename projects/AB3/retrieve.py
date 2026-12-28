from pathlib import Path
import urllib.request,json,csv,time,hashlib,sys,concurrent.futures

root=Path(sys.argv[1])
root.mkdir(parents=True,exist_ok=True)

def fetch(url):
    for t in (0,2,6):
        time.sleep(t)
        try:
            with urllib.request.urlopen(url,timeout=50) as f:
                return f.read()
        except Exception as ex:
            if t==6:
                raise

manifest=Path('cloudnet.csv')
if manifest.exists():
    rows=list(csv.DictReader(manifest.open()))
else:
    bykey={}
    for product,pid in [('rain-gauge','49ca09de'),('disdrometer','2a1ca46e')]:
        url='https://cloudnet.fmi.fi/api/files?site=juelich&product='+product+'&dateFrom=2024-06-01&dateTo=2024-08-31'
        for r in json.loads(fetch(url)):
            day=r['measurementDate']
            if pid not in r['filename'] or day=='2024-07-01':
                continue
            key=day,product
            if key not in bykey or r['updatedAt']>bykey[key]['updatedAt']:
                bykey[key]=r
    rows=[bykey[k] for k in sorted(bykey)]
    assert rows
    with manifest.open('w') as f:
        w=csv.DictWriter(f,fieldnames='measurementDate filename version pid updatedAt checksum downloadUrl'.split(),extrasaction='ignore',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def get(r):
    p=root/r['filename']
    try:
        data=p.read_bytes() if p.exists() else fetch(r['downloadUrl'])
        assert hashlib.sha256(data).hexdigest()==r['checksum'], 'hash mismatch'
        if not p.exists():
            p.write_bytes(data)
        return 1
    except Exception as ex:
        print(p,ex,flush=True)
        return 0

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    print('verified',sum(pool.map(get,rows)),len(rows))
