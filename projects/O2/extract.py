"""Retrieve public P18 CTD Exchange and retain one complete cast per station."""
import csv, io, hashlib, zipfile, urllib.request
from decimal import Decimal as D

for year,src in [(2007,"13782/33RO20071215"), (2016,"42302/33RO20161119")]:
    url = f"https://cchdo.ucsd.edu/data/{src}_ct1.zip"
    data = urllib.request.urlopen(url, timeout=90).read()
    print(year,url,len(data),hashlib.sha256(data).hexdigest())
    z = zipfile.ZipFile(io.BytesIO(data))
    grid = range(100,1001,2)
    found = {}
    with open(f"log{year}.csv","w") as log:
        report = csv.writer(log)
        report.writerow(["source","station","cast","missing","duplicate","invalid"])
        for file in sorted(z.namelist()):
            with z.open(file) as f:
                lines = (x.decode('latin1').strip() for x in f)
                meta = {}
                for line in lines:
                    if line.startswith("CTDPRS,"): break
                    if "=" in line and not line.startswith('#'):
                        k,v = line.split('=',1)
                        meta[k.strip()] = v.strip()
                cols = line.split(',')
                js = [cols.index(c) for c in ("CTDPRS","CTDOXY","CTDPRS_FLAG_W","CTDOXY_FLAG_W")]
                units = next(lines).split(',')
                assert [units[i] for i in js[:2]] == ["DBAR","UMOL/KG"]
                st,cast = int(meta["STNNBR"]),int(meta["CASTNO"])
                x = {}
                dup = bad = 0
                for line in lines:
                    if line.startswith("END_DATA"): break
                    row = line.split(',')
                    p,o,pf,of = [row[j].strip() for j in js]
                    p = D(p)
                    if 100<=p<=1000 and p%2==0:
                        dup += int(p in x)
                        bad += int(pf!='2' or of!='2' or D(o)<0)
                        x[int(p)] = o
                miss = len(grid)-len(x)
                report.writerow([file,st,cast,miss,dup,bad])
                if not (miss or bad or dup):
                    assert (st,cast) not in found
                    found[st,cast] = [st,cast,meta["LATITUDE"],meta["LONGITUDE"]," ".join(x[j] for j in grid)]
    with open(f"raw{year}.csv","w") as out:
        w = csv.writer(out)
        w.writerow(["station","cast","lat","lon","oxygen"])
        for st in sorted({a for a,b in found}):
            w.writerow(found[st,min(b for a,b in found if a==st)])
    print(len(z.namelist()),len(found),len({a for a,b in found}))
