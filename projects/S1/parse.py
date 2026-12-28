"""Extract only requested tables and audit week alignment."""
import csv,re,sys
from datetime import date,timedelta
from pathlib import Path
from hashlib import sha256


def tables(state,release,raw):
    text=raw.decode('latin-1').replace('\r','')
    sunday=release-timedelta(days=release.isoweekday())
    assert (release-sunday).days in (1,2)
    for stage in ['Planted','Emerged']:
        marker='Corn '+stage+' - Selected States'
        if marker not in text:
            assert not re.search('^Corn +'+stage+' ',text,re.M),release
            continue
        assert text.count(marker)==1
        block=text.split(marker)[1].split('\n\n')[0]
        rows=block.splitlines()
        idx=next(i for i,line in enumerate(rows) if line.lstrip().startswith('State '))
        headers=rows[idx].split(':')
        years=rows[idx+1].split(':')
        for j,day in [(2,sunday-timedelta(days=7)),(3,sunday)]:
            assert ' '.join(headers[j].split())==day.strftime('%B %-d,'),(release,headers,day)
            assert years[j].strip()==str(day.year)
        row=next(line for line in rows if line.lstrip().startswith(state+' '))
        cells=row.split(':')[1].split()
        assert len(cells)==4,(release,row)
        def aspercent(v):
            if v=='-':
                assert re.search(r'^-\s+Represents zero',text,re.M|re.I)
                return 0
            if v=='(NA)':
                return ''
            assert v.isdigit() and int(v)<=100,(release,v)
            return int(v)
        yield release,sunday,stage[0],aspercent(cells[2]),aspercent(cells[1]),row.rstrip()


def parse(cache,state):
    with open(state+'-sources.csv') as src,open(state+'.csv','w',newline='') as dest:
        out=csv.writer(dest)
        out.writerow('release sunday stage current previous raw'.split())
        for rec in csv.DictReader(src):
            raw=(cache/(rec['release']+'.txt')).read_bytes()
            assert sha256(raw).hexdigest()==rec['sha256']
            out.writerows(tables(state,date.fromisoformat(rec['release']),raw))


if __name__=='__main__':
    parse(Path(sys.argv[1]),sys.argv[2])
