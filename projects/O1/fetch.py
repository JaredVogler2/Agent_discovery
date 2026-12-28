"""Optionally re-extract selected source columns, preserving all 2016-23 season rows."""
import csv, gzip, hashlib, io, sys
from pathlib import Path
from urllib.request import urlopen

URL='https://www.ncei.noaa.gov/data/international-best-track-archive-for-climate-stewardship-ibtracs/v04r01/access/csv/ibtracs.WP.list.v04r01.csv'
FIELDS='SID SEASON BASIN NAME ISO_TIME TRACK_TYPE IFLAG USA_AGENCY USA_LAT TOKYO_LAT TOKYO_GRADE'.split()

def main(path):
    if not path.exists():
        with urlopen(URL,timeout=180) as r: path.write_bytes(r.read())
    stream=io.StringIO()
    out=csv.writer(stream,lineterminator='\n')
    out.writerow(FIELDS)
    count=0
    with path.open(encoding='utf-8-sig') as f:
        reader=csv.reader(f)
        columns=next(reader)
        index=[columns.index(k) for k in FIELDS]
        units=next(reader)
        for name in ['TOKYO_LAT','USA_LAT']:assert units[columns.index(name)]=='degrees_north'
        for row in reader:
            if 2016<=int(row[1])<=2023:
                out.writerow([row[i].strip() for i in index])
                count+=1
    text=stream.getvalue().encode()
    manifest=f'{URL}\nbytes {path.stat().st_size}\nsha256 {hashlib.sha256(path.read_bytes()).hexdigest()}\nsubset rows {count}\nsubset sha256 {hashlib.sha256(text).hexdigest()}\n'
    print(manifest)
    p=Path('raw.csv.gz')
    if p.exists():assert gzip.decompress(p.read_bytes())==text
    else:
        p.write_bytes(gzip.compress(text,mtime=0))
        Path('source.txt').write_text(manifest)

if __name__=='__main__':main(Path(sys.argv[1]))
