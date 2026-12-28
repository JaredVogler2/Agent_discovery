"""Summarize public BTS scheduled flights. No identifiers except carriers and airports."""
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import csv,io,gzip,hashlib,sys,zipfile

carriers='AA AS B6 DL F9 NK UA WN'.split()
fields='month origin dest carrier band completed cancelled capped_minutes uncapped_minutes late'.split()
audit_fields='month all_rows other_carriers invalid_flags diversions invalid_delay completed cancelled unassigned_band both_flags'.split()

def summarize(job):
    root,m,digest=job
    file=root/f'{m}.zip'
    with file.open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==digest
    totals=Counter()
    cells=defaultdict(lambda:[0]*5)
    basic=defaultdict(lambda:[0]*5)
    with zipfile.ZipFile(file) as z:
        [name]=[i for i in z.namelist() if i.lower().endswith('.csv')]
        with z.open(name) as raw:
            rows=csv.reader(io.TextIOWrapper(raw,encoding='latin1',newline=''))
            hdr=next(rows)
            cols={0:'Year',2:'Month',6:'Reporting_Airline',14:'Origin',23:'Dest',29:'CRSDepTime',
                  42:'ArrDelay',43:'ArrDelayMinutes',44:'ArrDel15',47:'Cancelled',49:'Diverted'}
            assert all(hdr[i]==v for i,v in cols.items())
            for r in rows:
                totals['all_rows']+=1
                assert len(r)==len(hdr) and r[0]=='2024' and int(r[2])==m
                c=r[6]
                if c not in carriers:
                    totals['other_carriers']+=1
                    continue
                if r[47] not in ('0.00','1.00') or r[49] not in ('0.00','1.00'):
                    totals['invalid_flags']+=1
                    continue
                cancel=r[47]=='1.00'
                diverted=r[49]=='1.00'
                if cancel and diverted:totals['both_flags']+=1
                if diverted and not cancel:
                    totals['diversions']+=1
                    continue
                if not cancel:
                    if not r[42]:
                        totals['invalid_delay']+=1
                        continue
                    minutes=float(r[42])
                    assert minutes.is_integer()
                    delay=max(0,int(minutes))
                    assert float(r[43])==delay and float(r[44])==(delay>=15)
                else:delay=0
                dep=int(r[29]) if r[29] else -1
                assert dep in (-1,2400) or (0<=dep<=2359 and dep%100<60)
                band=min(3,dep//600)
                if band==-1:totals['unassigned_band']+=1
                totals['cancelled' if cancel else 'completed']+=1
                key=r[14],r[23],c
                assert all(key)
                for counts in (cells[*key,band],basic[key]):
                    counts[0]+=not cancel
                    counts[1]+=cancel
                    counts[2]+=min(delay,180)
                    counts[3]+=delay
                    counts[4]+=delay>=15
    assert sum(totals[k] for k in audit_fields[2:8])==totals['all_rows']
    for key,counts in basic.items():
        others=[cells.get((*key,b),[0]*5) for b in range(-1,4)]
        assert list(map(sum,zip(*others)))==counts
    print(m,totals,flush=True)
    return [m,*[totals[k] for k in audit_fields[1:]]],[[m,*k,*cells[k]] for k in sorted(cells)]

def main(root):
    jobs=[(root,int(r['month']),r['sha256']) for r in csv.DictReader(open('manifest.csv'))]
    assert [j[1] for j in jobs]==list(range(1,13))
    with ProcessPoolExecutor(3) as pool:
        out=list(pool.map(summarize,jobs))
    with open('audit.csv','w') as a,gzip.GzipFile('cells.csv.gz','wb',mtime=0) as z,io.TextIOWrapper(z) as f:
        w=csv.writer(f,lineterminator='\n')
        b=csv.writer(a,lineterminator='\n')
        w.writerow(fields)
        b.writerow(audit_fields)
        for audit,rows in out:
            b.writerow(audit)
            w.writerows(rows)

if __name__=='__main__':
    main(Path(sys.argv[1]))
